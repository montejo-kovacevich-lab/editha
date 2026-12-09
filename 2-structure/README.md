# 2 · Structure

Step 2 of [*editha*](../README.md). Step-by-step instructions: [label reader guide](https://montejo-kovacevich-lab.github.io/editha/label-reader.html).

Sorts the raw transcription from step 1 into Darwin Core fields. This version is tuned for museum specimen labels.

| File | Input | Output |
|---|---|---|
| `2-data-structuring-V.3.0.html` | The step 1 CSV | Darwin Core CSV plus a `Tags` column |

Open the file in your browser, drop in your files and paste an API key. All API calls go directly from the page to OpenAI or Anthropic; nothing is uploaded anywhere else. Results, prompts and settings are kept in the browser (localStorage) until you click **Start over**.

**GBIF-ready output.** Step 2 names its columns with Darwin Core terms, the standard GBIF uses, so the finished spreadsheet needs no renaming. Before publishing, add the fields that are not on a label (such as `occurrenceID` and `basisOfRecord`) and remove the helper columns (`Tags`, `.parse1`, `.parse2`, `.source`). See [Getting data into GBIF](../README.md#getting-data-into-gbif).

The page has a **Simplified mode** and an **Export run info** button (counts, tokens, settings and full prompts, for a methods section).

Previous: [1 · Transcribe](../1-transcribe/). Next: [3 · Check](../3-check/).
