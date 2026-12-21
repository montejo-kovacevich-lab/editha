<h1><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/editha-logo-horizontal-dark.svg"><img src="docs/brand/editha-logo-horizontal.svg" alt="editha" height="96"></picture></h1>

*crop · transcribe · structure biodiversity data*

By Christina Panagaki, Bianca Sarcani and Gabriela Montejo-Kovacevich.

Turn pictures of handwritten and typed text into a spreadsheet you can search, then check the result before you rely on it. Specimen labels, field notebooks, ledgers, or any other text in an image. No coding needed.

**Step-by-step guides: [montejo-kovacevich-lab.github.io/editha](https://montejo-kovacevich-lab.github.io/editha/)**

## 1. Download

1. **[Click here to download editha (ZIP file)](https://github.com/montejo-kovacevich-lab/editha/archive/refs/heads/main.zip)**.
   (Or, on this page, click the green **Code** button, then **Download ZIP**.)
2. **Unzip it.** On a Mac, double-click the ZIP file. On Windows, right-click it and choose **Extract All**.
3. Move the folder it makes, **`editha-main`**, somewhere you will find it again, such as Documents.

Inside are two folders, one for each part of editha.

## 2. Use it

| Step | What it does | Where | How to start it |
|---|---|---|---|
| **0 · Find & crop** *(optional)* | Finds each piece of text in a photo (for example the labels under a pinned specimen) and saves it as its own picture. | `0-find-and-crop` | Install Python once, then double-click the installer in `install_mac` or `install_windows`. [Guide](https://montejo-kovacevich-lab.github.io/editha/label-finder.html) |
| **1 · Transcribe** | An AI model writes down exactly what each picture says. | `1-3-read-and-check` | Double-click `1-3-read-and-check.html`. It opens in your browser, with steps 1, 2 and 3 as tabs. [Guide](https://montejo-kovacevich-lab.github.io/editha/label-reader.html) |
| **2 · Structure** | Sorts the text into columns: date, place, collector and so on. | `1-3-read-and-check` | Click **2** at the top, then *Use the result of step 1*. |
| **3 · Check** | Flags doubtful values, reads them again, and you correct what is left. | `1-3-read-and-check` | Click **3** at the top, then *Use the result of step 2*. |

- **Skip step 0** if you already have one picture per label, page or item.
- **One step only?** Each step is also a page of its own, in `1-3-read-and-check/individual-apps`. Keep `1-3-read-and-check.html` next to the `individual-apps` folder.
- **Steps 1 to 3 need a key** from OpenAI or Anthropic (an API key). They charge a small amount per picture. Try 10 pictures first.
- **Several records on one page** (ledgers, notebooks)? In step 2 set *Records per image* to *Several*, step 3 handles them by itself.
- **Browser:** any current browser works. Reopening last time's folder in one click needs Chrome or Edge; in Safari and Firefox the normal folder picker opens instead.
- The instructions to the AI in this version are set up for specimen labels. You can change them for other kinds of text.

## 3. Your data

- Step 0 runs on your computer. Steps 1 to 3 send each picture from your browser straight to OpenAI or Anthropic, and nowhere else.
- The result is a spreadsheet (CSV) with standard [Darwin Core](https://dwc.tdwg.org/) column names, ready for **GBIF**. Before publishing, add the columns that are not on the label (such as `occurrenceID` and `basisOfRecord`) and remove the helper columns (`Tags`, `.parse1`, `.parse2`, `.source`). [More on GBIF](https://montejo-kovacevich-lab.github.io/editha/label-reader.html#gbif).

---

Technical details: [`0-find-and-crop/README.md`](0-find-and-crop/README.md) and [`1-3-read-and-check/README.md`](1-3-read-and-check/README.md).
