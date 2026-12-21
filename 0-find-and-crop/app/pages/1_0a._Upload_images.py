import os
import random
import shutil
from pathlib import Path

import streamlit as st

from backend.folder_picker import browse_input

# editha logo at the top of the sidebar, linking to the guides (display only)
st.logo(str(Path(__file__).resolve().parents[1] / "assets" / "editha-logo-horizontal.svg"),
        size="large", link="https://montejo-kovacevich-lab.github.io/editha/label-finder.html",
        icon_image=str(Path(__file__).resolve().parents[1] / "assets" / "editha-mark.svg"))

current_proj = st.session_state.get("current_project", "No project selected")
st.info(f"Current project: **{current_proj}**")

PROJECT_ROOT = Path(__file__).resolve().parents[1] / "projects" / current_proj
DATA_FOLDER = PROJECT_ROOT / "data" / "01_train_val_subset"

if current_proj != "No project selected":
    os.makedirs(DATA_FOLDER, exist_ok=True)

st.title("Step 0a · Upload images")

col1, col2=st.columns(2)

with col1:
    st.markdown("""
    Choose how many images to start with. The app learns from the boxes you draw on
    them, so a small, well-chosen set goes a long way. Use more images if:
    * The objects you want to find are complex or detailed
    * They vary a lot between images in colour, shape or position
    * Use fewer if they always look much the same
    """)

with col2:
    st.image(str(Path(__file__).resolve().parents[1] / "assets" / "learning_curve.png"))

image_dir = browse_input(
    "Folder containing your images (your originals are never changed)",
    state_key="upload_image_dir",
    prompt="Choose the folder with your images",
    placeholder="/full/path/to/your/images",
)
st.caption(
    "Accepted image types: **JPG, JPEG, PNG, TIF, TIFF** (capital letters are fine, "
    "for example `.JPG`). Only files directly inside this folder are used; "
    "sub-folders and other file types are skipped. "
    "Importing again **replaces** the images (and boxes) already imported in this project."
)



n_images = st.number_input(
    "Ammount of images the model will train on",
    min_value=1,
    value=20,
    step=1
)

if st.button("Import images"):

    if not os.path.isdir(image_dir):
        st.error("That folder does not exist.")
        st.stop()

    # Keep the original directory available as the prediction source in Step 0d.
    st.session_state["prediction_source_directory"] = str(
        Path(image_dir).expanduser().resolve()
    )

    # Find all supported image files
    image_extensions = {".jpg", ".jpeg", ".png", ".tif", ".tiff"}

    image_files = [
        f for f in Path(image_dir).iterdir()
        if f.suffix.lower() in image_extensions
    ]

    if len(image_files) == 0:
        st.error(
            "No images found in that folder. The app looks for JPG, JPEG, PNG, TIF or TIFF "
            "files directly inside it (sub-folders are not searched)."
        )
        st.stop()

    if n_images > len(image_files):
        st.warning(
            f"Only {len(image_files)} images found. Importing all of them."
        )
        n_images = len(image_files)

    selected = random.sample(image_files, n_images)

    # Importing again replaces the earlier set: remove the images brought in before,
    # the boxes drawn on them and the training set built from them, so Step 0b only
    # shows the new images. Your original files are never touched.
    for old in DATA_FOLDER.iterdir():
        if old.is_file():
            old.unlink()
    (PROJECT_ROOT / "data" / "annotations.json").unlink(missing_ok=True)
    shutil.rmtree(PROJECT_ROOT / "data" / "02_yolo_dataset", ignore_errors=True)
    for key in ("annotations", "annotate_index", "annotate_rev", "annotate_current"):
        st.session_state.pop(key, None)

    progress = st.progress(0)

    for i, img in enumerate(selected, start=1):
        shutil.copy2(img, DATA_FOLDER / img.name)
        progress.progress(i / n_images)

    st.success(f"Imported {n_images} random images!")
    st.info("Continue to Step 0b.")

