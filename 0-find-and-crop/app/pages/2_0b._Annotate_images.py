"""Step 0b - Annotate labels directly in the app (no CVAT / Docker needed).

Boxes are drawn with the small drawing component in ``backend/box_annotator``. They
are saved as soon as they change, and again when the user clicks Next or Previous, so
there is no separate Save button. They are stored per image in ``data/annotations.json``
(original-image pixel coordinates) and turned into a YOLO dataset with the "Build
training set" button.

Clicking Next on an image without boxes saves it as "nothing to find here".
"""

from pathlib import Path

import streamlit as st

from backend.box_annotator import box_annotator, image_to_data_url
from backend.dataset import (
    build_yolo_dataset,
    list_images,
    load_annotations,
    render_yolo_labels,
    save_annotations,
)
from backend.images import exif_orientation, load_rgb, make_display_image, raw_to_upright_box

# editha logo at the top of the sidebar, linking to the guides (display only)
st.logo(str(Path(__file__).resolve().parents[1] / "assets" / "editha-logo-horizontal.svg"),
        size="large", link="https://montejo-kovacevich-lab.github.io/editha/label-finder.html",
        icon_image=str(Path(__file__).resolve().parents[1] / "assets" / "editha-mark.svg"))

current_proj = st.session_state.get("current_project", "No project selected")
st.info(f"Current project: **{current_proj}**")

PROJECT_ROOT = Path(__file__).resolve().parents[1] / "projects" / current_proj
ORIGINAL_DIR = PROJECT_ROOT / "data" / "01_train_val_subset"
ANNOTATIONS_FILE = PROJECT_ROOT / "data" / "annotations.json"
DATASET_DIR = PROJECT_ROOT / "data" / "02_yolo_dataset"

img_size = 800  # px; longest side of the image shown in the browser


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

LOADER_VERSION = 3  # bump when load_rgb or this function changes so cached images are dropped


@st.cache_resource(show_spinner="Loading image…", max_entries=40)
def get_display_image(path_str: str, mtime: float, max_side: int, version: int = LOADER_VERSION):
    img = load_rgb(Path(path_str))
    display, scale = make_display_image(img, max_side)
    # img.size == (width, height)
    return display, scale, img.size, image_to_data_url(display)


def get_state():
    """Initialise session state on first visit."""
    if "annotations" not in st.session_state:
        st.session_state.annotations = load_annotations(ANNOTATIONS_FILE)
    if "annotate_index" not in st.session_state:
        st.session_state.annotate_index = 0
    if "annotate_rev" not in st.session_state:
        # per-image revision counter: bumping it gives the component a fresh
        # key so it forgets its boxes after we change them in Python
        st.session_state.annotate_rev = {}


def persist():
    save_annotations(ANNOTATIONS_FILE, st.session_state.annotations)


def set_boxes(name: str, boxes: list, size: tuple[int, int]):
    """Store *boxes* (original pixels) for image *name* and write to disk."""
    st.session_state.annotations[name] = {
        "width": int(size[0]),
        "height": int(size[1]),
        "boxes": [[float(v) for v in b] for b in boxes],
        "frame": "upright",  # coordinates refer to the EXIF-corrected (upright) image
    }
    persist()


def migrate_legacy_entries(annotations: dict, images: list[Path]) -> int:
    """Boxes saved by the first version of this page were drawn on the raw
    pixel grid (photos with an EXIF rotation tag appeared upside down).  Move
    them into the upright frame once, so they match what is trained on now."""
    by_name = {p.name: p for p in images}
    changed = 0
    for name, entry in annotations.items():
        if entry.get("frame") == "upright" or name not in by_name:
            continue
        orientation = exif_orientation(by_name[name])
        w, h = int(entry.get("width", 0)), int(entry.get("height", 0))
        if orientation != 1 and w and h:
            entry["boxes"] = [raw_to_upright_box(b, w, h, orientation) for b in entry.get("boxes", [])]
            if orientation >= 5:
                entry["width"], entry["height"] = h, w
        entry["frame"] = "upright"
        changed += 1
    return changed


def bump_rev(name: str):
    st.session_state.annotate_rev[name] = st.session_state.annotate_rev.get(name, 0) + 1


def component_key(name: str) -> str:
    return f"annot::{name}::{st.session_state.annotate_rev.get(name, 0)}"


def to_original(display_boxes: list, scale: float) -> list:
    """Display pixels -> original pixels."""
    return [[round(float(v) * scale, 2) for v in box] for box in display_boxes]


def save_current_image():
    """Save whatever is on the current image. Used by Next / Previous, so that
    moving on is enough: boxes the drawing component last reported are kept, and an
    image with no boxes at all is saved as "nothing to find here"."""
    current_info = st.session_state.get("annotate_current")
    if not current_info:
        return
    name = current_info["name"]
    value = st.session_state.get(component_key(name))
    if isinstance(value, dict) and value.get("token") == f"{name}:{st.session_state.annotate_rev.get(name, 0)}":
        set_boxes(name, to_original(value["boxes"], current_info["scale"]), current_info["size"])
    elif name not in st.session_state.annotations:
        set_boxes(name, [], current_info["size"])


def go(delta: int, n: int):
    save_current_image()
    st.session_state.annotate_index = max(0, min(n - 1, st.session_state.annotate_index + delta))


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------

st.title("Step 0b · Annotate")
st.write(
    "Draw a box around **every object** you want the app to find. Your boxes are saved "
    "automatically. When you are done with an image, click **Next**."
)

get_state()
images = list_images(ORIGINAL_DIR)
n_images = len(images)

if n_images == 0:
    st.warning(
        f"No images found in `{ORIGINAL_DIR.relative_to(PROJECT_ROOT)}`. "
        "Go back to Step 0a and import some images first."
    )
    st.stop()

# Drop annotations for images that are no longer present (e.g. after the user
# cleared data/original and imported a new sample).
present = {p.name for p in images}
stale = [k for k in st.session_state.annotations if k not in present]
if stale:
    for k in stale:
        del st.session_state.annotations[k]
    persist()

annotations = st.session_state.annotations
if migrate_legacy_entries(annotations, images):
    persist()
index = min(st.session_state.annotate_index, n_images - 1)
st.session_state.annotate_index = index
current = images[index]
name = current.name

done = sum(1 for p in images if p.name in annotations)
remaining = n_images - done

# --- progress ---------------------------------------------------------------
st.progress(done / n_images, text=f"Image {index + 1} of {n_images} · {remaining} still to do")


# --- annotator --------------------------------------------------------------

with st.expander("How to annotate", expanded=done == 0):
    st.markdown(
        """
- **Draw** a box: click and drag on an empty part of the image.
- **Move or resize** a box: click it to select it, then drag it, or drag one of its handles.
- **Delete** a box: select it, then press **Delete** on your keyboard or click the **✕** in its corner.
- When you are done with an image, click **Next**. Your boxes are saved automatically.
- If an image has nothing to find, just click **Next** without drawing. That teaches the app what to ignore.
- Once you have been through every image, click **Build training set** below.
"""
    )

try:
    display_img, scale, original_size, data_url = get_display_image(
        str(current), current.stat().st_mtime, img_size, LOADER_VERSION
    )
except Exception as error:
    st.error(f"Could not open `{name}`: {error}")
    st.stop()

# What go() needs to know about the image on screen when the user clicks Next.
st.session_state.annotate_current = {"name": name, "scale": scale, "size": original_size}

entry = annotations.get(name)
saved_boxes = entry["boxes"] if entry else []
display_boxes = [[v / scale for v in box] for box in saved_boxes]  # original px -> display px

rev = st.session_state.annotate_rev.get(name, 0)
token = f"{name}:{rev}"
result = box_annotator(
    data_url,
    width=display_img.size[0],
    height=display_img.size[1],
    boxes=display_boxes,
    token=token,
    key=component_key(name),
)

# The component reports its boxes after every change. Save when they differ from what is stored.
if isinstance(result, dict) and result.get("token") == token:
    new_boxes = to_original(result["boxes"], scale)
    # tolerant comparison so float round-tripping cannot cause needless saves
    if entry is None or [[round(float(v), 2) for v in b] for b in saved_boxes] != new_boxes:
        set_boxes(name, new_boxes, original_size)
        entry = annotations[name]
        saved_boxes = entry["boxes"]
        done = sum(1 for p in images if p.name in annotations)


# --- navigation and status --------------------------------------------------

# Next is green (matching the boxes), Clear boxes is red.
st.markdown(
    """
    <style>
    .st-key-next_button button { background-color: #1f9d55; border-color: #1f9d55; color: #fff; }
    .st-key-next_button button:hover:not(:disabled) { background-color: #178246; border-color: #178246; color: #fff; }
    .st-key-clear_button button { background-color: #d93025; border-color: #d93025; color: #fff; }
    .st-key-clear_button button:hover:not(:disabled) { background-color: #b9261d; border-color: #b9261d; color: #fff; }
    </style>
    """,
    unsafe_allow_html=True,
)

nav_prev, nav_next, status_col, clear_col = st.columns([1, 1, 3, 1], vertical_alignment="center")
with nav_prev:
    st.button(
        "◀ Previous", width="stretch", disabled=index == 0,
        on_click=go, args=(-1, n_images),
    )
with nav_next:
    st.button(
        "Next ▶" if index < n_images - 1 else "Done ✓", width="stretch",
        type="primary", key="next_button", on_click=go, args=(1, n_images),
    )
with status_col:
    if entry is None:
        st.caption("Not saved yet. Draw your boxes, or click **Next** if there is nothing to find.")
    elif saved_boxes:
        st.caption(f"✓ Saved: {len(saved_boxes)} box(es) · {original_size[0]}×{original_size[1]} px original")
    else:
        st.caption("✓ Saved: nothing to find on this image")
with clear_col:
    if st.button("Clear boxes", width="stretch", disabled=not saved_boxes, key="clear_button",
                 help="Remove every box on this image."):
        set_boxes(name, [], original_size)
        bump_rev(name)
        st.rerun()

# --- build dataset ----------------------------------------------------------
st.divider()
st.subheader("Build training set")
st.caption(
    f"Copies your images to `{(DATASET_DIR / 'images').relative_to(PROJECT_ROOT)}` and saves the box "
    f"positions to `{(DATASET_DIR / 'labels').relative_to(PROJECT_ROOT)}`. "
    "80% is used for learning and 20% is kept back to check the results. "
    "Your originals are not changed."
)

unannotated = [p.name for p in images if p.name not in annotations]
build_anyway = True
if unannotated:
    st.warning(
        f"{len(unannotated)} image(s) still have no boxes: "
        + ", ".join(unannotated[:5]) + (" …" if len(unannotated) > 5 else "")
    )
    build_anyway = st.checkbox(
        "Build anyway — treat those images as having nothing to find", value=False
    )

total_boxes = sum(len(e.get("boxes", [])) for e in annotations.values())
if total_boxes == 0:
    st.info("Draw at least one box before building the training set.")

if st.button(
    "Build training set", type="primary", icon=":material/dataset:",
    disabled=not build_anyway or total_boxes == 0,
):
    with st.spinner("Building the training set…"):
        try:
            out = build_yolo_dataset(ORIGINAL_DIR, annotations, DATASET_DIR)
        except Exception as error:
            st.error(f"Could not build the training set: {error}")
        else:
            n_train = len((out / "train.txt").read_text().splitlines())
            n_val = len((out / "val.txt").read_text().splitlines())
            st.success(
                f"Training set ready in `{out.relative_to(PROJECT_ROOT)}`: "
                f"{n_train} images to learn from, {n_val} kept back for checking, {total_boxes} boxes in total."
            )
            st.info("Continue to Step 0c to train the model.")
            st.session_state["dataset_built"] = True

# --- verify what the model will actually see --------------------------------
if (DATASET_DIR / "train.txt").is_file():
    with st.expander("Check your boxes (what the app will learn from)", expanded=st.session_state.pop("dataset_built", False)):
        st.caption(
            "These are the saved files, read back exactly the way the app will read them when it learns. "
            "Every red box should sit around an object. If not, fix the boxes above and build again."
        )
        built = sorted((DATASET_DIR / "images").glob("*/*.*"))
        if built:
            pick = st.selectbox("Image", options=built, format_func=lambda p: f"{p.parent.name}/{p.name}")
            label_file = DATASET_DIR / "labels" / pick.parent.name / f"{pick.stem}.txt"
            try:
                st.image(render_yolo_labels(pick, label_file), caption=f"{pick.name} · {label_file.name}")
            except Exception as error:
                st.error(str(error))
