<h1><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/editha-lockup-dark.svg"><img src="docs/brand/editha-lockup.svg" alt="editha" height="96"></picture></h1>

*crop · transcribe · structure biodiversity data*

**Turn pictures of handwritten and typed labels into a spreadsheet you can search, then check the result before you rely on it.**

A no-code pipeline in four steps: **0 · Find & crop**, **1 · Transcribe**, **2 · Structure**, **3 · Check**. It uses YOLO to find the text in a photo and a vision-language model, through an API key, to read and structure it.

*editha* works on any text: labels, ledgers, notebooks, forms, signs. It will have modules specialised for **museum specimen labels** and **biodiversity archives**, plus one more **open-ended** module for any other kind of text.

The structured output is built to be **GBIF-ready**: its columns use Darwin Core, the standard that GBIF (the Global Biodiversity Information Facility) uses for specimen records. See [Getting data into GBIF](#getting-data-into-gbif) below.

It is aimed at people who can't code. Nothing is uploaded anywhere except directly from your browser to OpenAI or Anthropic.

## Guides

**Start here: [the *editha* guides](https://montejo-kovacevich-lab.github.io/editha/)**. Plain-language instructions for what *editha* does and how to run each part: an [overview](https://montejo-kovacevich-lab.github.io/editha/), a [Find & crop guide](https://montejo-kovacevich-lab.github.io/editha/label-finder.html) (step 0) and a [Read & check guide](https://montejo-kovacevich-lab.github.io/editha/label-reader.html) (steps 1 to 3).

## The pipeline

*editha* is four steps in two parts: **Find & crop** (step 0) is the app in `0-find-and-crop` (it uses YOLO and needs Python), and **Read & check** (steps 1 to 3) is the three pages in `1-3-read-and-check` (they use an AI model through an API key). Each folder has a README with instructions.

| Step | Folder | What it does | In | Out | Needs |
|---|---|---|---|---|---|
| **0 · Find & crop** (optional) | [`0-find-and-crop/`](0-find-and-crop/) | Finds each label in a photo and saves it as its own picture. A YOLOv8 model finds the text (labels, pages, or any object) in a photo and crops each to its own image. If the pretrained model misses things on a new collection, train a free model with a small number of annotated images. | specimen photos | label crops | Python 3.10+ (one-click installer for macOS and Windows) |
| **1 · Transcribe** | [`1-3-read-and-check/`](1-3-read-and-check/) | An AI model reads each image and writes down exactly what it says, with no tidying up: the first reading (parse 1). | label crops | raw text CSV | A browser and an OpenAI or Anthropic API key |
| **2 · Structure** | [`1-3-read-and-check/`](1-3-read-and-check/) | Sorts the text into date, place, collector and so on, in Darwin Core columns. | raw text CSV | Darwin Core CSV | The same |
| **3 · Check** | [`1-3-read-and-check/`](1-3-read-and-check/) | Flags doubtful records, re-reads them from the image (parses 2 and 3), and lets a human correct what is left. | Darwin Core CSV + crops | checked Darwin Core CSV | The same |

For ledger or notebook pages that hold many records per image, steps 2 and 3 have a **several records per image** version (V.3.1 and V.4.1); see the [read and check README](1-3-read-and-check/README.md#several-records-per-image-ledger-and-notebook-pages).

Step 0 runs on your own computer. Only the label crops go to the API, directly from your browser to OpenAI or Anthropic. Skip step 0 if you already have images of individual labels, notebook pages or ledger scans.

The pages for steps 1 to 3 in this version are tuned for **museum specimen labels**. Modules for biodiversity archives and a more open-ended module are planned.

## Getting data into GBIF

The columns editha produces are named with [Darwin Core](https://dwc.tdwg.org/) terms (for example `eventDate`, `locality`, `recordedBy`), which is the standard GBIF uses. So you do not have to rename anything to publish. Before you upload, two things are usually left for you to do:

- **Add the fields that are not on the label.** GBIF requires a few things that labels rarely carry, such as a unique identifier for each record (`occurrenceID`) and the type of record (`basisOfRecord`). Add them as new columns in a spreadsheet program, since the AI can only read what is printed on the label. Check [GBIF's current requirements](https://www.gbif.org/publishing-data) for the full list.
- **Remove the helper columns.** The files include extra columns for checking, such as `Tags`, `.parse1`, `.parse2` and `.source`. They are not Darwin Core, so leave them out of what you publish.

editha does not publish anything to GBIF for you. You upload the finished spreadsheet yourself, for example through your institution's data publisher or a GBIF publishing tool.
