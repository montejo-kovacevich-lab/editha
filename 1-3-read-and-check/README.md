# 1–3 · Read & check (1 · Transcribe, 2 · Structure, 3 · Check)

Steps 1 to 3 of [*editha*](../README.md). Step-by-step instructions: [Read & check guide](https://montejo-kovacevich-lab.github.io/editha/label-reader.html).

The museum specimen label version of the three steps that use an AI model (a vision LLM). They are three standalone single-file HTML apps. Open a file in your browser, drop in images or CSVs, paste an API key. All API calls go directly from the page to OpenAI or Anthropic; nothing is uploaded anywhere else. Results, prompts and settings are kept in the browser (localStorage) until you click **Start over**.

| File | Step | Input | Output |
|---|---|---|---|
| `1-transcribe-ocr-V.5.2.html` | 1. Transcribe | Folder of label images (the crops from [step 0](../0-find-and-crop/), or images you already have) | CSV: `Specimen.image, Image.name, Segments, Model, Original.px, Sent.px` |
| `2-data-structuring-V.3.2.html` | 2. Structure | Step 1 CSV | Darwin Core CSV plus `Model` and `Tags` columns. *Records per image* sets the rows: one per label, one per specimen (all its labels sent together; adds `Labels`), or several per page (ledgers; adds `Record.no`) |
| `3-manual-checks-reruns-V.4.0.html` | 3. Check | Step 2 CSV, folder of crops, optional specimen photos | Checked CSV (*Save checked CSV*), Parse 2/3 CSVs, comparison CSV, run info |
| `3-manual-checks-reruns-V.4.1.html` | 3. Check, **several records per image** | The step 2 CSV made with *Several* (has `Record.no`), folder of page images | The same outputs, one row per record; comparison CSV adds `Record.no` and the identifier column |

Step 1 gives the first reading of each label (parse 1).

With *One per specimen* in step 2, `Image.name` is the specimen, not a label image, so in step 3 choose the folder of whole-specimen photos as the image folder (they are matched by name). `prompts/structuring-one-per-specimen-NHM.txt` is a prompt written for that mode (NHM London Lepidoptera); load it with *Load prompt*. Changes in this version: [CHANGES-V.5.2-V.3.2.md](CHANGES-V.5.2-V.3.2.md). Step 3 flags doubtful records, re-reads them from the image (parses 2 and 3), reports how often the readings agree, and lets you correct what is left by hand.

**GBIF-ready output.** Step 2 names its columns with Darwin Core terms, the standard GBIF uses, so the finished spreadsheet needs no renaming. Before publishing, add the fields that are not on a label (such as `occurrenceID` and `basisOfRecord`) and remove the helper columns (`Tags`, `.parse1`, `.parse2`, `.source`). See [Getting data into GBIF](https://montejo-kovacevich-lab.github.io/editha/label-reader.html#gbif).

## Several records per image (ledger and notebook pages)

V.3.0 and V.4.0 assume one record per image (a label). For ledger or notebook pages with 8–45 records on each, use **V.3.1** (step 2) and **V.4.1** (step 3). In V.3.1, set **Records per image** to *Several (ledger or notebook pages)*; the default, *One (labels)*, behaves exactly as V.3.0. V.4.1 needs no setting: it switches to several-records mode when the step-2 CSV has a `Record.no` column. Exactly what differs from V.3.0 and V.4.0 is listed in [CHANGES-V.3.1-V.4.1.md](CHANGES-V.3.1-V.4.1.md). Step 1 and step 0 are unchanged.

Each app has the same header: the editha logo and the steps 0 to 3, which open the other pages in a new tab. Each also has a **Simplified mode** and an **Export run info** button (counts, tokens, settings and full prompts, for a methods section).
