# Changes

What each version of steps 1 to 3 (the pages in `1-3-read-and-check`) changed, for the Methods. Newest first.

## 1-3-read-and-check.html: steps 1 to 3 in one page

- `1-3-read-and-check.html` shows the three apps as tabs and loads them from `individual-apps/` (the apps moved there). Nothing is built or copied, and nothing needs installing.
- The step links 1 to 3 switch tabs. Step 2 has *Use the result of step 1*; step 3 has *Use the result of step 2* and *Use the images from step 1*. These pass the same CSV that *Save* writes, so results are identical to saving and loading by hand.
- The apps gained only these hooks (at the end of each file), which do nothing when an app is opened on its own. Step 1's CSV is now built in one function used by both *Save* and the hand-over. No change to prompts, models, requests or outputs.

## Step 1 V.5.2 and step 2 V.3.2

Christina Panagaki's V.5.2 (step 1) and V.3.1 (step 2), merged by hand into the restyled apps. Step 2 V.3.2 also keeps the several-records option of our earlier V.3.1, so it replaces both `2-data-structuring-V.3.0.html` and `2-data-structuring-V.3.1.html`. Step 3 is unchanged; only V.4.1 is kept, because with a CSV that has no `Record.no` column it sends the same requests as V.4.0 (tested).

### Step 1: `1-transcribe-ocr-V.5.2.html` (was V.3.0)

All of Christina's V.5.2 changes, unchanged:

1. **Reasoning effort** setting (default, low, medium, high, xhigh, max). OpenAI only; hidden in simplified mode. *default* sends nothing, so requests are the same as in V.3.0.
2. **CSV** gains `Original.px` and `Sent.px` (image size before and after preprocessing).
3. **Run info** also records: temperature and effort as OpenAI reports them, whether Claude used thinking, how requests were sent (at once or Batch API), automatic retries (per run, label and model, plus a RETRIES section), and image sizes.
4. **Prompt builder:** the fixed part now describes a single cropped label ("transcribe only the main label; ignore partial text from other labels at the crop edges") with its own Additional guidance; suggestions and the contradiction fixer keep the fixed part word for word. The built-in default prompt is unchanged.
5. **Describe-your-collection helper:** at most 6 general items (was 10); no layout or code formats.
6. **Clearer errors** when an image can't be opened (empty file, wrong extension, not an image).
7. **Models:** gpt-6.2-astra, gpt-6.2-sol and gpt-6.1-terra added to the menu.

### Step 2: `2-data-structuring-V.3.2.html`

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

### Step 3 with *One per specimen*

No change to step 3. It finds images by the file name in `Image.name`, which is now the specimen id, so choose the folder of whole-specimen photos as the image folder. Parse 2 then reads the whole specimen photo.

### Tested with a mocked API

Browser tests against a mocked OpenAI endpoint (no real model, no key):

- **Step 1:** one image; effort sent, the reported effort and temperature recorded, image size recorded.
- **Step 2, all three modes:** the requests sent, the effort setting, the prompt opening sentence, the saved CSV and Run info. Also switching mode after loading a CSV.
- **Step 3:** a *One per specimen* CSV matched to specimen photos by name.

Not tested: a real model, the Batch API, or step 3 parse 2 on specimen photos.

## Step 2 V.3.1 and step 3 V.4.1 (several records per image)

For the Methods text. V.3.1 was step 2 V.3.0 plus a *Records per image* setting (now part of V.3.2); V.4.1 is step 3 V.4.0 plus a several-records mode that switches on when the CSV has a `Record.no` column. Step 0 and step 1 are unchanged.

**Not changed (in either version):** default prompts, default models, column names `Image.name`, `Segments` and `Tags`, the selected field names, and everything in **one-record** mode. With *Records per image: One (labels)* (V.3.1) or a CSV without `Record.no` (V.4.1), requests, saved CSVs and verdicts are the same as in V.3.0 and V.4.0 (tested: same requests, byte-identical CSVs).

### Step 2: V.3.1 (now in `2-data-structuring-V.3.2.html`)

1. **New setting, *Records per image***: *One (labels)* (default) or *Several (ledger or notebook pages)*. Remembered in the browser, printed in Run info. Changing it after results exist asks first and clears them. A saved checkpoint is only restored in the mode it was made in.
2. **Prompt.** In *Several* mode the page-written JSON block begins "Return only valid JSON: an array with one object per record, in page order. Each object looks like this:" followed by the same one-object template. The *Write prompt* helper gets the matching instruction. The one-record wording is unchanged. If the prompt's JSON block does not ask for an array, the page asks before running whether to update it.
3. **User message.** *Several* mode sends "Extract structured metadata from this OCR transcription of one page. Return one record per specimen entry, in page order, as a JSON array." in place of the one-label sentence.
4. **Parsing.** New parser accepts an array of objects, a single object (one record), or a wrapper object (`{"records": [...]}`, also results, data, items, entries, rows, specimens, labels, lines), with or without ``` fences and surrounding prose. It finds the first complete `{…}` or `[…]` (brackets inside strings and things like `[illegible]` in prose are not mistaken for JSON). Real-time and batch runs both use it. The old first-`{`-to-last-`}` slice (`extractJson`) is kept, unchanged, for the contradiction checks.
5. **Results.** Each image holds a list of records, each with `Record.no` (1, 2, 3 … in page order). An empty list is a success with 0 records (shown as a warning). A reply that is cut off (output limit, or brackets never closed) fails that image with a "reply was cut off" message; no partial records are kept. In *Several* mode no output cap is set for OpenAI and Anthropic's `max_tokens` is 16384 (8192 in one-record mode); the batch request omits `max_tokens` (2048 in one-record mode).
6. **Saved CSV (several).** One row per record. Columns: `Specimen.image, Image.name, Record.no,` the selected fields, `Raw.transcription, Tags`. `Image.name` and `Raw.transcription` repeat on every row of a page. `Tags` are computed per record (plus any manual tags of the image). Images with no records, failed images and pending images have no rows. The one-record CSV is unchanged.
7. **Raw transcription.** The step-1 `Segments` are joined with line breaks (`\n`) in *Several* mode so each ledger line stays on its own line.
8. **Counts.** "Done — 6 images, 124 records structured, 0 errors"; Run info says "Records per image", images and records, and how many images returned 0 records. Re-run, failed-image and contradiction logic are per image.

### Step 3: V.4.1 (`3-manual-checks-reruns-V.4.1.html`)

1. **Switch.** If the CSV has a `Record.no` column, every row is one record (the unit is Image.name + Record.no). New *Column role assignment* entries: *Record number* (found automatically, `—` turns the mode off) and *Record identifier* (default `catalogNumber`). Without `Record.no` the page works as V.4.0. Several-records reads are stored under their own keys, apart from one-record reads.
2. **Parse 2 and 3.** One request per image **and checked column**, using the same page image; the built-in prompt asks for that column's value for every record on the page as an array of `{ "<identifier column>": "", "value": "" }` in page order (a custom prompt that does not ask for an array gets a "RECORDS PER IMAGE" paragraph appended). Output limit: Anthropic `max_tokens` 16384; a cut-off reply fails the image-column with "The reply was cut off…". Parse 3 re-reads an image-column once if any record on it AGREEs, and only those records count for stability.
3. **Matching to parse 1.** By the identifier, lower-cased with everything but letters and digits removed. Left-over values are matched by order only when parse 1 and parse 2 found the same number of records for the image. A parse-2 value that matches no parse-1 record becomes its own row with no `Record.no`.
4. **Verdicts** (AGREE / COMPATIBLE / DISAGREE …) are per record and column, with the same rules as V.4.0. A record found by only one parse is `DISAGREE - first found nothing` or `DISAGREE - second found nothing`. A record is compared in a column where parse 1 tagged it or parse 2 found a value.
5. **Review.** The whole page image is shown, the slip names "Record #n · <identifier> value", the table lists `image · #n · identifier`, and search also matches the identifier. Marks, unsure flags and typed corrections belong to a record and column.
6. **Comparison CSV** gets `Record.no` and the identifier column after `Image.name`; all other columns unchanged. The corrected CSV and parse-2/parse-3 CSVs have one row per record (plus one row per parse-2 value with no parse-1 record); the corrected CSV's `.parse1/.parse2/.source/.uncertain/.markers` columns are per record.
7. **`extractJson()`** (also used for contradiction checks) keeps the first-`{`-to-last-`}` behaviour when that works; when it fails it falls back to the first complete `{…}` or `[…]` (a list yields its first object). One-record replies that parsed before parse identically; replies that failed before can now succeed.
8. **Run info** states the mode, columns and matching rule.

### Tested with a mocked API

All of the above was run in a browser against a mocked OpenAI endpoint (no real model, no key, no real Ahlmark pages): a 124-record, six-page ledger CSV (8, 12, 45, 20, 9 and 30 records per page), one-record regression checks, reply formats (array, single object, wrapper, fenced, empty, cut off, not JSON), identifier matching cases (spaces, missing records, extra records, no identifiers with equal and with different counts), parse 3, and the exports. Not tested: a real model, real handwriting, batch mode against the real API.
