# 1 · Transcribe

Step 1 of [*editha*](../README.md). Step-by-step instructions: [label reader guide](https://montejo-kovacevich-lab.github.io/editha/label-reader.html).

A vision LLM reads each label image and writes out what it says (the first reading, parse 1). This version is tuned for museum specimen labels.

| File | Input | Output |
|---|---|---|
| `1-transcribe-ocr-V.3.0.html` | Folder of label images (the crops from [step 0](../0-find-and-crop-text/), or images you already have) | CSV: `Specimen.image, Image.name, Segments, Model` |

Open the file in your browser, drop in your files and paste an API key. All API calls go directly from the page to OpenAI or Anthropic; nothing is uploaded anywhere else. Results, prompts and settings are kept in the browser (localStorage) until you click **Start over**.

The page has a **Simplified mode** and an **Export run info** button (counts, tokens, settings and full prompts, for a methods section).

Next: [2 · Structure](../2-structure/).
