# Arm B — design notes (Paul Rand suite applied)

Method, all five marks: one-color master first, color added after (Rand: test in
black and white first); ≤4 SVG elements incl. background, ≤3 flat colors, zero
gradients/filters (`svg_economy` gate); every load-bearing color dark enough to
survive grayscale thresholding and ≥3:1 on white — no pale yellow/cyan
(`fax_channel_loss` + `wcag_3_to_1` gates, Enron lesson); color and mono share
identical geometry by construction (`one_color` gate); strokes/slits ≥24px on a
512 grid and big filled masses for `micro_scale` (16px) and `blur_survival`;
symmetric, optically centered compositions (center-of-mass penalty).

## beacon — coastal lighthouse safety service
Abstracted, not illustrated: lamp disc with white light-hole, two red beam
wedges, tapered tower with two white band slits — 3 shapes total (Westinghouse
element economy). Red spot color against navy = contrast, not matching
(Direction covers). Beams + tower balance top/bottom mass; bbox centered.
Criteria: Visibility, Memorability (disc-between-wedges silhouette),
Durability. Gates: one_color, fax (navy/red both fax-dark), micro_scale.

## ember — small-batch coffee roaster
One form, two meanings: a flame-tipped coffee bean split along its own
S-crease — left half roast-brown, right half ember-orange, white crease slit
carries the separation in mono. No cup/steam cliché (Distinctiveness;
logo-as-vessel, not literal product). Single silhouette survives blur/fax;
orange darkened to #B34700 so it never drops out in grayscale.
Criteria: Distinctiveness, Memorability, Timelessness. Gates: fax_channel_loss,
svg_economy (3 shapes), blur_survival.

## voltpath — EV charging network
The path is the mark: an open route ring (network loop) with a bolt escaping
through its gap — journey + energy in 2 elements, no plug/car clipart
(Jakob's Law: ring-and-bolt reads instantly; Hick's Law: one idea).
Bolt amber darkened to #B45309 for WCAG/fax; 48px ring stroke holds at 16px.
Criteria: Useability, Visibility, Universality. Gates: micro_scale,
wcag_3_to_1, one_color.

## storynest — children's public library
Open book as nest bowl: two page-wings (teal/blue, playful two-tone split at a
24px spine gap) cradling one orange egg/sun disc — story + nest + warmth
without a drawn bird or house (visual pun, UPS-style emotional hook; Tesler:
complexity absorbed into one gesture a child can redraw). Big simple masses
for young readers and favicon sizes alike.
Criteria: Universality, Memorability, Distinctiveness. Gates: micro_scale,
blur_survival, one_color (pages merge, spine gap and disc remain).

## aegis — cybersecurity firm
Earned continuity: keep the shield silhouette the category trusts, replace the
checkmark cliché with a watchful white eye and red pupil (the aegis as
guardian gaze). Negative-space eye is 120px tall, pupil 68px — both survive
16px and fax; navy/red are fax-dark. Murphy's Law: no thin circuit traces to
break under compression, print, or engraving.
Criteria: Distinctiveness, Visibility, Durability. Gates: fax_channel_loss,
micro_scale, svg_economy (3 shapes).
