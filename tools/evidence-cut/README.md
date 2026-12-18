# The San Lázaro file · evidence-video template

A 25-second, 1080p editorial proof of concept. The five beats are an animated Natural Earth location graphic, the newspaper identifier, a match cut to the same identifier in a cropped original record, a second original-document crop, and a card stating the limit of the evidence. It is a private test cut, not an episode or an export from a browser recording. The browser-styled excerpt is explicitly labeled as a reconstruction. The opening map goes from globe to a city marker, not to street footage.

## Rebuild or reuse

Requires Python 3.10+, Pillow, FFmpeg with libx264 and AAC, and the DejaVu fonts (set `FONT_DIR` to their folder if needed). Example on a machine that already has Python, FFmpeg and those fonts:

```sh
python -m pip install -r requirements.txt
python render.py --out san-lazaro-sample.mp4
python render.py --stills review
```

Edit `project.json` to change the five durations (integer seconds), headline, coordinates, case ID, lower thirds, source URLs, conclusion, and each crop's highlight rectangle `[left, top, right, bottom]` in 0–1 image coordinates. The first source card uses a typographic excerpt; the second and third use PNG crops. Replace only those images and text to reuse it for a new story. For different beat counts or transitions, edit `frame()` and the track cues in `render.py`. The music bed is generated in the renderer; no stock audio or voiceover.

## Source ledger and visual edits

- **00–05 · Location:** Natural Earth [1:110m land vectors](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson), [public-domain terms](https://www.naturalearthdata.com/about/terms-of-use/). Drawn map, schematic pin for the district, not a contemporaneous image.
- **05–10 · Newspaper:** [Crónica de Hoy report, English translation and correction hosted by Narco News](https://www.narconews.com/Issue14/mexicancapitol1.html), paragraph containing the case number. Use only the identifier and preceding two words, not the other claims in the story. Retypeset, explicitly labeled.
- **10–15 · Official record:** [PGR Acta 16, p. 3, §6.1](https://stastdgv2portfgr032.blob.core.windows.net/transparencia/AccesoalaInformacion/Actas2008/Acta_16.pdf#page=3). Rasterized at 190 dpi. Crop box x/y 264,614 to 1420,682. Outline is editorial. The committee authorized more time to check for additional records.
- **15–21 · Disclosure:** [PGR Acta 18, p. 6, §III.3.1](https://stastdgv2portfgr032.blob.core.windows.net/transparencia/AccesoalaInformacion/Actas2008/Acta_18.pdf#page=6). Rasterized at 190 dpi. Crop box 178,1140 to 1460,1329. The majority proposed not answering whether the requested file existed, citing protected preliminary-investigation information. This is not a finding about the underlying allegation or the final court outcome.
- **21–25 · End card:** Editorial summary; no additional claim.

[Full shot map and change protocol](https://chatgpt.com/space/page_d8eb183f860081918bc5a7f6dcd73901). Source PDFs were retrieved for this cut; the hashes below identify those exact versions. The template includes only the necessary crops, not the full PDFs. Recheck rights, translations, unresolved facts, and redactions before publication.

## Source SHA-256
    Acta 16 PDF: c0ef96d288911df5561b36a14861f6f3836d3bfb9fe3258fe3360c29199751ca
    Acta 18 PDF: 950fcd11b4f853a0f69c1e55f30f5a8bb583956cff18f5a5792230b0cc40308f
    Natural Earth vectors: 9e0729ee253ca7d7a5c4ae9395fb1902264c5377c52e224d13dd85010e2835d9

## Start a new video

Use the no-real-records example as a clean starting point:

```sh
python render.py --project examples/synthetic.json --out template-preview.mp4
```

Edit the location label, camera center, visual captions, timings, and callouts in JSON. Use an approved real crop when a shot changes from an illustrative card to evidence. Keep the altered photo or frame and the source that supports it separate. The standard project remains the original San Lázaro example. Its [rendered preview in Library](https://chatgpt.com/library?file_id=libfile_fde3_f-87c1abf9c31881918c336d108cab95be_2d92767b3c5081919e702bdf8d1401bd&account_id=personal) may require the owner's account; the project can be rendered directly from this repo.
