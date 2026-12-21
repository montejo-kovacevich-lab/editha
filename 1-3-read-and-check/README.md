# 1–3 · Read & check (1 · Transcribe, 2 · Structure, 3 · Check)

Steps 1 to 3 of [*editha*](../README.md). Step-by-step instructions: [Read & check guide](https://montejo-kovacevich-lab.github.io/editha/label-reader.html).

The museum specimen label version of the three steps that use an AI model (a vision LLM). They are three standalone single-file HTML apps in `individual-apps/`. `1-3-read-and-check.html` shows all three as tabs in one page and passes each step's result to the next (*Use the result of step N*), so you do not have to save and load CSVs between steps; it loads the apps from `individual-apps/`, so keep the two together. Nothing needs installing or building. Open a file in your browser, drop in images or CSVs, paste an API key. All API calls go directly from the page to OpenAI or Anthropic; nothing is uploaded anywhere else. Results, prompts and settings are kept in the browser (localStorage) until you click **Start over**.

| File | Step | Input | Output |
|---|---|---|---|
| `1-3-read-and-check.html` | 1 to 3 | | Steps 1, 2 and 3 as tabs in one page (the three apps below) |
| `individual-apps/1-transcribe-ocr-V.5.2.html` | 1. Transcribe | Folder of label images (the crops from [step 0](../0-find-and-crop/), or images you already have) | CSV: `Specimen.image, Image.name, Segments, Model, Original.px, Sent.px` |
| `individual-apps/2-data-structuring-V.3.2.html` | 2. Structure | Step 1 CSV | Darwin Core CSV plus `Model` and `Tags` columns. *Records per image* sets the rows: one per label, one per specimen (all its labels sent together; adds `Labels`), or several per page (ledgers; adds `Record.no`) |
| `individual-apps/3-manual-checks-reruns-V.4.1.html` | 3. Check | Step 2 CSV, folder of crops (or page images, or specimen photos), optional specimen photos | Checked CSV (*Save checked CSV*), Parse 2/3 CSVs, comparison CSV, run info. One row per record when the CSV has `Record.no` |

Step 1 gives the first reading of each label (parse 1). Step 3 flags doubtful records, re-reads them from the image (parses 2 and 3), reports how often the readings agree, and lets you correct what is left by hand.

**GBIF-ready output.** Step 2 names its columns with Darwin Core terms, the standard GBIF uses, so the finished spreadsheet needs no renaming. Before publishing, add the fields that are not on a label (such as `occurrenceID` and `basisOfRecord`) and remove the helper columns (`Tags`, `.parse1`, `.parse2`, `.source`). See [Getting data into GBIF](https://montejo-kovacevich-lab.github.io/editha/label-reader.html#gbif).

## Records per image

Step 2's *Records per image* setting decides what one row is:

- **One per label** (default): one request and one row per label.
- **One per specimen**: all labels of a specimen are sent in one request and give one row; `Image.name` is the specimen and `Labels` lists its label images. In step 3, choose the folder of whole-specimen photos as the image folder (matched by name). `prompts/structuring-one-per-specimen-NHM.txt` is a prompt written for this mode (NHM London Lepidoptera); load it with *Load prompt*.
- **Several** (ledger or notebook pages): one row per record, numbered in `Record.no`. Step 3 switches to several-records mode by itself when it sees that column.

What changed in each version is listed in [docs/CHANGES.md](../docs/CHANGES.md).

Each app has the same header: the editha logo and the steps 0 to 3, which open the other pages in a new tab (inside `1-3-read-and-check.html` the steps 1 to 3 switch tabs instead). After renaming an app for a new version, change its name in the `APPS` list in `1-3-read-and-check.html`. Each also has a **Simplified mode** and an **Export run info** button (counts, tokens, settings and full prompts, for a methods section).
