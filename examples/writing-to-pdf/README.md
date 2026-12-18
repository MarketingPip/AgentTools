# Writing to PDF: runnable smoke example

The [role prompt](../../prompts/writing-to-pdf.md) takes supplied material to a checked export. [Editable Markdown](sample.md) is deliberately synthetic. For this fixture install [Pandoc](https://pandoc.org/installing.html), Poppler tools (pdfinfo and pdftotext) through your operating system package manager, and the [project-pinned Playwright Chromium](../../tools/device-qa-kit/browser/README.md). This path uses Pandoc Markdown → HTML and Chromium HTML → PDF; it does not need a TeX distribution.

Run `bash render.sh /tmp/studio-handoff-example.pdf` from this folder with a new output filename. It creates the PDF, verifies one A4 page and a text marker, and refuses to replace the old output. Open the PDF and inspect the layout as well. This fixture does not validate tagged PDF/accessibility, and it is not a general renderer for untrusted documents.

[Download the verified example PDF](studio-handoff-example.pdf). The test opened the generated file, verified one A4 page and extracted the expected marker. Use the Markdown source when making a new version.
