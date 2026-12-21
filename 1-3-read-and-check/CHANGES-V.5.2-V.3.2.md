# What changed in V.5.2 (step 1) and V.3.2 (step 2)

Christina Panagaki's V.5.2 (step 1) and V.3.1 (step 2), merged by hand into the restyled apps. Step 2 V.3.2 also keeps the several-records option of our earlier V.3.1, so it replaces both `2-data-structuring-V.3.0.html` and `2-data-structuring-V.3.1.html`. Step 3 (V.4.0, V.4.1) is unchanged.

## Step 1: `1-transcribe-ocr-V.5.2.html` (was V.3.0)

All of Christina's V.5.2 changes, unchanged:

1. **Reasoning effort** setting (default, low, medium, high, xhigh, max). OpenAI only; hidden in simplified mode. *default* sends nothing, so requests are the same as in V.3.0.
2. **CSV** gains `Original.px` and `Sent.px` (image size before and after preprocessing).
3. **Run info** also records: temperature and effort as OpenAI reports them, whether Claude used thinking, how requests were sent (at once or Batch API), automatic retries (per run, label and model, plus a RETRIES section), and image sizes.
4. **Prompt builder:** the fixed part now describes a single cropped label ("transcribe only the main label; ignore partial text from other labels at the crop edges") with its own Additional guidance; suggestions and the contradiction fixer keep the fixed part word for word. The built-in default prompt is unchanged.
5. **Describe-your-collection helper:** at most 6 general items (was 10); no layout or code formats.
6. **Clearer errors** when an image can't be opened (empty file, wrong extension, not an image).
7. **Models:** gpt-6.2-astra, gpt-6.2-sol and gpt-6.1-terra added to the menu.

## Step 2: `2-data-structuring-V.3.2.html`

1. ***Records per image* has three options:**
   - *One per label*: as V.3.0.
   - *One per specimen* (Christina): all labels of a specimen are sent in one request, in file-name order, each as "Label N:" followed by its lines. User message: "Extract structured metadata for this museum specimen from the transcriptions of its labels." The CSV has one row per specimen; `Image.name` is the specimen id and a new `Labels` column lists its label images. The built-in prompt's opening sentence ("…ONE label… each is processed separately…") is swapped for a specimen version; the rest of the prompt is unchanged.
   - *Several (ledger or notebook pages)*: as our V.3.1.
2. **Reasoning effort** setting (Christina), as in step 1. Sent only with structuring requests, including the Batch API; recorded per run in Run info.
3. **CSV:** a `Model` column in all three modes (Christina).
4. **Date-order reminder** is skipped when the prompt already says "day-month-year" (Christina). The built-in prompt says so, so the reminder no longer appears with it.
5. **Models:** the same three OpenAI models added.

**Not taken from Christina's V.3.1:**
- Her default prompt and default fields. The built-in GBIF-ready prompt stays (her prompt drops `scientificName`, `basisOfRecord`, `accessionNumber` and `occurrenceRemarks`, and gives two-digit years as `--MM-DD`). It is saved verbatim as `prompts/structuring-one-per-specimen-NHM.txt` and can be used with *Load prompt*.
- Segments joined with line breaks in every mode. Line breaks are used in *One per specimen* and *Several*; *One per label* keeps spaces, so its requests match V.3.0.
- The `v31:` prefix on saved browser settings. It kept her new default prompt from being overridden by prompts saved by V.3.0; with the built-in prompt unchanged it isn't needed, and dropping it keeps saved keys and prompts.

## Step 3 with *One per specimen*

No change to step 3. It finds images by the file name in `Image.name`, which is now the specimen id, so choose the folder of whole-specimen photos as the image folder. Parse 2 then reads the whole specimen photo.

## Tested with a mocked API

Browser tests against a mocked OpenAI endpoint (no real model, no key):

- **Step 1:** one image; effort sent, the reported effort and temperature recorded, image size recorded.
- **Step 2, all three modes:** the requests sent, the effort setting, the prompt opening sentence, the saved CSV and Run info. Also switching mode after loading a CSV.
- **Step 3:** a *One per specimen* CSV matched to specimen photos by name.

Not tested: a real model, the Batch API, or step 3 parse 2 on specimen photos.
