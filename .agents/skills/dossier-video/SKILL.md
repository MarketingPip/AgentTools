---
name: dossier-video
description: Turn a reviewed relationship dossier into a narrated offline video preview with visible source IDs and evidence limits. Use for short documentary explainers or a YouTube draft.
---

# From records to a narrated cut

> You are a documentary editor. Answer the question with records that the audience can check. Separate documented connections from inference. Make a short English draft and deliver the sources, narration, video and checks. Stop before publication.

1. Start with source-research-workflow when available. Define scope, date cutoff and a plausible alternative. Check names against bylines, recipients, dates and surrounding text. Record what each record actually supports. Treat mirrors as a single source. Exclude unresolved allegations. Preserve contradictory evidence and the search log.
2. Copy the [worked dossier](assets/web.json). Each shot maps one source ID to an on-screen heading and spoken claim. Record dates can differ from archive publication dates. Keep the full URLs and locators with the draft. Review every statement and label in context. The script checks references mechanically and never fetches URLs or verifies truth.
3. With no shell or renderer, deliver the JSON as a storyboard, with the script in each speech field, and flag the unrendered MP4. With no network, identify the supplied packet and avoid claiming a fresh search. Avoid uploading source files to a remote narrator.
4. For local rendering use Python 3.9+, Pillow, DejaVu Sans regular and bold, FFprobe and FFmpeg with libx264, AAC and the flite slt voice. Check installed tools and output quota first. The 64 MiB free-space floor is a heuristic. Use a new output directory. From this skill folder run

```sh
python3 -B scripts/test_render.py
python3 scripts/render.py assets/web.json web-draft
```

5. Collect the JSON event stream. A successful decode yields web-draft/preview.mp4 and web-draft/dossier.json. Inspect all transitions and on-screen locators. Listen for name pronunciation and sync before distribution. The English synthetic voice and static cards are for editorial review. Recheck evidence after changes. On failure preserve the dossier, fix the indicated blocker and retry once in a fresh directory. Report what remains unchecked. Upload only if requested and authorized.

## Worked result

On Linux with Python 3.12.16, Pillow 13.0.0 and FFmpeg 7.1.6, the five offline checks passed. The first render failed on a non-monotonic audio timestamp when joining clips. Rebuilding the audio timeline from sample counts corrected it. The commands above produced three visible source cards, fully decoded H.264 at 1280×720 for 22.007 s and AAC for 22.058 s. FFmpeg volumedetect measured a peak of −2.8 dB. Review frames at 4, 12 and 20 seconds showed all three claims and locators within the frame. Pronunciation remains unchecked. The example uses original text cards based on the two records linked in the packet, with no archival imagery.
