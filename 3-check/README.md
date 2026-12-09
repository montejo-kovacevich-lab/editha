# 3 · Check

Step 3 of [*editha*](../README.md). Step-by-step instructions: [label reader guide](https://montejo-kovacevich-lab.github.io/editha/label-reader.html).

Manual review and re-reads: records that look doubtful are flagged and re-read from the image (parses 2 and 3), the app reports how often the readings agree, and you correct what is left by hand. The page is titled "Multi-parsing and manual corrections".

| File | Input | Output |
|---|---|---|
| `3-manual-checks-reruns-V.4.0.html` | The step 2 CSV, the folder of label crops, optionally the specimen photos | Corrected CSV, Parse 2 and 3 CSVs, comparison CSV, run info |

Open the file in your browser, drop in your files and paste an API key. All API calls go directly from the page to OpenAI or Anthropic; nothing is uploaded anywhere else. Results, prompts and settings are kept in the browser (localStorage) until you click **Start over**.

**GBIF-ready output.** Step 2 names its columns with Darwin Core terms, the standard GBIF uses, so the finished spreadsheet needs no renaming. Before publishing, add the fields that are not on a label (such as `occurrenceID` and `basisOfRecord`) and remove the helper columns (`Tags`, `.parse1`, `.parse2`, `.source`). See [Getting data into GBIF](../README.md#getting-data-into-gbif).

The page has a **Simplified mode** and an **Export run info** button (counts, tokens, settings and full prompts, for a methods section).

Previous: [2 · Structure](../2-structure/).
