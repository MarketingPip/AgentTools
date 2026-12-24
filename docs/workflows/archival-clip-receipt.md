# Archival clip receipt (v1)

Use this add-on when a documentary, explainer, lesson, or other edit calls for an **actual recorded person or event**. It extends the existing [source research](../../.agents/skills/source-research-workflow/SKILL.md), [production studio](../../.agents/skills/production-studio/SKILL.md), and [evidence review](../../.agents/skills/evidence-review/SKILL.md) workflows. It does not replace their source ledger, shot manifest, or acceptance receipt.

A transcript lead, an available recording, permission to use it, a verified excerpt, a rendered video, and authorization to publish are six different things. Preserve that distinction. This is a human-reviewed receipt contract with a machine-readable example, **not an implemented JSON Schema, legal ruling, automatic license checker, or recording verifier**.

## 1. Admit the recording, not just the event

1. Define the exact claim, alternative or contradictory context, desired use, distribution, jurisdiction, commercial/campaign context, and what must remain unchanged. Use only supported relationships; footage of two people in the same setting is not proof of a crime, agreement, or private interaction.
2. Locate the original recording producer/custodian and the exact item or version. Record event date separately from upload and retrieval dates. Note the publisher, catalog ID, stable link, original provenance, mirror/derivative chain, and any cuts or re-encoding. A search result, transcript, or matching title is only a lead until checked against the actual recording.
3. Check recording-specific acquisition and reuse terms before obtaining or using the media. Research access is not redistribution permission. Identify rights for each selected video/audio track and underlying content (music, graphics, photographs, third-party recordings, and other material). Record the terms' version/date, scope, exclusions, attribution and independent review. An archive's catalog or a software license is not automatically a media license. If the requested use depends on a statutory exception, obtain a suitably qualified review rather than treating a classifier as a legal determination. Do not contact a custodian, pay, send a file, or publish without the necessary authorization.
4. Only access permitted recordings through authorized methods. Record bytes, SHA-256 and media properties for the exact local original. Never invent a file hash or infer the recording's identity from its title. Keep the original untouched; label derivative, reconstructed and generated visuals separately. Never acquire or reproduce protected music without authorized access to supplied/connected material; an unknown soundtrack blocks audio use. Do not add code-generated music.
5. Reopen the source and inspect the actual selected video and audio, including context before and after. Identify the speaker and verify the narrow wording against the actual recording. A transcript, ASR output, caption file, or player timestamp alone is not an audition or identity check. Do not splice away a qualification, fabricate a voice, or turn attributed allegations into facts.

### Recording-specific official guidance

- [Library of Congress: Using the Congressional Recordings](https://guides.loc.gov/congressionalav/use?loclr=lawfaq), updated July 7, 2025, explains locating House/Senate proceedings and distinguishes event timing from recording access. Its copy-order procedure for House and Senate floor recordings requires recipients to be prepared to sign a restriction against political **or commercial** use. Check the current actual order/conditions before assuming an excerpt is available for a given distribution. This is a particular duplication channel, not a blanket claim about every online copy.
- [Senate floor recording regulations adopted December 20, 2024, Congressional Record S7317](https://www.govinfo.gov/content/pkg/CREC-2024-12-20/html/CREC-2024-12-20-pt1-PgS7317-3.htm), §§3–5 and reproduced S.Res.28 §5: the Senate chamber recording/depository rules prohibit political campaign use, require a written non-campaign agreement for applicable recipients, and retain Senate property rights. A qualifying news organization's written-agreement exception is not an exception to the campaign-use condition. Do not conflate these rules with the LOC's particular duplication form, House rules, a broadcaster's edited footage, or a generic permission for commercial use. Verify the actual recording and applicable channel/terms independently.
- [LOC Moving Image Research Center: obtaining copies](https://www.loc.gov/research-centers/moving-image/using-the-reading-room/obtaining-copies-of-moving-image-materials/) and [National Screening Room rights and access](https://www.loc.gov/collections/national-screening-room/about-this-collection/rights-and-access/) are additional leads; their direct pages were unavailable during this audit. Consult the current item record and terms; do not infer a specific license from the collection name.
- The [official Remotion skills](https://github.com/remotion-dev/skills) already cover composition, trimming, captions, metadata, and rendering. Use the installed compatible version's documentation and existing production pipeline; do not install a second editor just to implement this receipt. [Remotion timing and trimming](https://www.remotion.dev/docs/timing) distinguishes source trim from timeline placement and playback rate. Remotion's license is independent of archive-recording rights.

## 2. Bind source time to the edit

Record the actual media stream ID, presentation timestamp (PTS), timebase, first presentation time, edit list/start offset, duration, and any transform. A rational is an object with integer numerator `n` and strictly positive integer denominator `d`; a timebase also requires positive `n`. Negative PTS can exist; normalized elapsed time must match the admitted presentation timeline. Use half-open intervals `[in,out)`, with `out > in`, within the actual selected track. Do not equate a player clock, caption offset, VFR frame index, drop-frame label, or absolute PTS without evidence of the mapping. Decode actual sample/frame boundaries, especially audio with differing edit lists or track origins.

**Synthetic timing example:** video timebase `1/90000`, presentation origin PTS `9000000` = 100 s. In PTS `10980000` = 122 s; out PTS `11340000` = 126 s. Subtract the source presentation origin: elapsed cue `[22,26)` seconds. For an independently confirmed component whose source clock uses these normalized seconds at composition 30 fps and playback rate 1, source trim is 660 frames, selected duration 120 frames, composition start 300, output interval `[300,420)`. These are timeline units, not proof of actual decoded source-frame indices. The edit list, component behavior, source/audio alignment, and first/last decoded samples/frames must be checked. If the actual component uses a different source clock, VFR mapping, or retiming, recompute or stop; do not blindly multiply timestamps by FPS.

Record captions, mute, crop, rate, transitions and source/output mapping. Keep the qualifier and attribution visible with the claim. Verify an actual exported artifact independently; don't call a storyboard, source project, or one timestamp proof of a complete video.

## 3. Recording receipt

Keep one receipt per proposed recording/excerpt alongside the existing claim and production ledgers. All sections below are required; unknown or unavailable evidence is explicitly `null` or an empty list, never a fabricated value. IDs are local nonsecret strings. Dates/timestamps are ISO when known. SHA-256 is lowercase 64-hex when hashing actual material; `null` means not hashed. Evidence references point to a real observed artifact or reviewer receipt (not a self-attested claim).

| Section | Required information and types |
| --- | --- |
| Identity | `schema` fixed string `archival-clip-receipt-v1`; `fixture` boolean; `receipt_id`, `claim_id`, `shot_id`, `ledger_ref` strings. Fixture receipts are never actual admission evidence. |
| Intended use | `format`, `audience`, `distribution`, `jurisdiction` strings or null; `commercial`, `campaign` booleans or null. Null scope cannot clear rights for that use. |
| Recording | `event_date`, `publication_date`, `retrieved_at`, `producer`, `publisher`, `catalog_id`, `item_url`, `version`, `speaker_role`, `locator`, `provenance_group` strings or null; `derivative_chain` array of locators and transformations. |
| Asset | `access_basis`, `acquisition_method`, `sha256`, `container`, `probe_ref` strings or null; `bytes` nonnegative integer or null; `tracks` array. Each track has unique `id` string, `kind` video/audio/other, `codec`, `timebase` positive rational, `presentation_origin_pts`, `first_pts`, `end_pts_exclusive` integers or null, `edit_list_ref` string or null. Unknown timing means no exact cue claim. |
| Rights | `selected_track_ids` array of distinct known track IDs; `track_reviews` array with one row per selected track: track ID, terms locator/version, rightsholder or custodian, underlying-content rows (type/owner/terms/status), permitted uses and restrictions, acquisition/reuse basis, attribution, independent reviewer/date/status and evidence reference. Strings or null where unknown; status verified/partial/blocked/failed/unknown. No track cleared by another track's permission. Include the restrictions of the actual copy/channel. |
| Cue | `transcript_ref`, `transcript_version`, `offset_basis`, `speaker_ref`, `context_before_ref`, `context_after_ref`, `narrow_claim`, `actual_audition_ref`, `actual_video_review_ref`, `alignment_ref` strings or null; `ranges` array of selected track IDs, integer PTS in/out and normalized elapsed rational in/out. Every used track aligned to actual source; unknown does not pass. |
| Edit | `source_sha256`, `component_version`, `source_clock_ref`, `render_ref`, `output_sha256`, `decode_review_ref` strings or null; `composition_fps`, `playback_rate` positive rational or null; `start_frame`, `end_frame_exclusive`, `trim_before_frames`, `duration_frames` nonnegative integers or null; `transforms` array of described changes. No output acceptance until actual independently decoded review. |
| Decision | Five separate items `source_identity`, `rights_for_use`, `cue_alignment`, `render_acceptance`, `publication_authorization`; each status enum verified/partial/blocked/failed/unknown, evidence reference/reviewer/date (strings or null), reason and next action strings. |

**Metadata-only example:** this fixture demonstrates the data shape and an honest blocked/partial handoff. It is fictional, contains no real recording or release rights, and must never be promoted without replacing it with actual verified evidence.

```json
{
  "schema": "archival-clip-receipt-v1",
  "fixture": true,
  "receipt_id": "fixture-receipt",
  "claim_id": "fixture-claim",
  "shot_id": "fixture-shot",
  "ledger_ref": "fixture-ledger",
  "intended_use": {
    "format": "documentary",
    "audience": "general",
    "distribution": "public",
    "jurisdiction": null,
    "commercial": false,
    "campaign": false
  },
  "recording": {
    "event_date": null,
    "publication_date": null,
    "retrieved_at": null,
    "producer": null,
    "publisher": null,
    "catalog_id": null,
    "item_url": null,
    "version": null,
    "speaker_role": null,
    "locator": "synthetic timing example",
    "provenance_group": null,
    "derivative_chain": []
  },
  "asset": {
    "access_basis": null,
    "acquisition_method": null,
    "sha256": null,
    "bytes": null,
    "container": null,
    "probe_ref": null,
    "tracks": [
      {
        "id": "fixture-video",
        "kind": "video",
        "codec": null,
        "timebase": {"n": 1, "d": 90000},
        "presentation_origin_pts": 9000000,
        "first_pts": 9000000,
        "end_pts_exclusive": 11700000,
        "edit_list_ref": null
      }
    ]
  },
  "rights": {
    "selected_track_ids": ["fixture-video"],
    "track_reviews": [
      {
        "track_id": "fixture-video",
        "terms_locator": null,
        "terms_version": null,
        "rightsholder_or_custodian": null,
        "underlying_content": [],
        "permitted_uses": [],
        "restrictions": [],
        "acquisition_basis": null,
        "reuse_basis": null,
        "attribution": null,
        "reviewer": null,
        "review_date": null,
        "status": "unknown",
        "evidence_ref": null
      }
    ]
  },
  "cue": {
    "transcript_ref": null,
    "transcript_version": null,
    "offset_basis": "synthetic normalized presentation clock",
    "speaker_ref": null,
    "context_before_ref": null,
    "context_after_ref": null,
    "narrow_claim": null,
    "actual_audition_ref": null,
    "actual_video_review_ref": null,
    "alignment_ref": null,
    "ranges": [
      {
        "track_id": "fixture-video",
        "in_pts": 10980000,
        "out_pts_exclusive": 11340000,
        "elapsed_in": {"n": 22, "d": 1},
        "elapsed_out": {"n": 26, "d": 1}
      }
    ]
  },
  "edit": {
    "source_sha256": null,
    "component_version": null,
    "source_clock_ref": null,
    "composition_fps": {"n": 30, "d": 1},
    "playback_rate": {"n": 1, "d": 1},
    "start_frame": 300,
    "end_frame_exclusive": 420,
    "trim_before_frames": 660,
    "duration_frames": 120,
    "transforms": [],
    "render_ref": null,
    "output_sha256": null,
    "decode_review_ref": null
  },
  "decision": {
    "source_identity": {"status": "unknown", "evidence_ref": null, "reviewer": null, "date": null, "reason": "No recording.", "next_action": "Locate exact source."},
    "rights_for_use": {"status": "blocked", "evidence_ref": null, "reviewer": null, "date": null, "reason": "No actual license.", "next_action": "Verify recording and selected tracks."},
    "cue_alignment": {"status": "partial", "evidence_ref": null, "reviewer": null, "date": null, "reason": "Timing arithmetic only.", "next_action": "Inspect actual source and context."},
    "render_acceptance": {"status": "unknown", "evidence_ref": null, "reviewer": null, "date": null, "reason": "No render.", "next_action": "Render and independently decode after admission."},
    "publication_authorization": {"status": "blocked", "evidence_ref": null, "reviewer": null, "date": null, "reason": "No permission to publish.", "next_action": "Review actual output and obtain authorization."}
  }
}
```

For actual receipts, underlying-content rows must identify relevant content, owner or custodian, terms locator, status and evidence. An empty list means none documented; it does not prove absence. Closed-schema validation is a future implementation, not claimed by this example. Use the following conditions as independent acceptance criteria:

- **Include clip:** not a fixture; authorized actual recording bytes independently identified; every selected track and underlying content verified for intended use; actual speaker, cue, surrounding context and source clock independently checked; no misleading cut. Visual-only use requires separately authorized visual rights and verified removal/exclusion of audio, not inferred audio permission.
- **Accept export:** clip admission plus actual render, exact output hash, independent decoded output/frame review and audio audition where used; confirm source trim, track identity, captions/qualification and sync at cut boundaries. A silent export is explicitly silent and never an audition.
- **Publish:** separately reviewed intended use/rights/attribution, actual accepted export and explicit authorization. A verified inclusion or export does not grant publication.

## 4. Acceptance/refusal examples (all synthetic)

1. **Eligible clip, not publication:** a fictional recording owner supplied a local interview with expressly approved documentary use, all tracks and underlying rights resolved, source hash and actual speaker/cue/context independently checked. The timing arithmetic above is applicable only after actual component/source-clock verification. Include the clip in the draft; still require actual render review and separate publication authorization.
2. **Unknown mirror:** a public upload has matching title/speaker but unidentified original recording, altered offset and unknown terms. Hold clip acquisition/use; preserve the lead and use an original sourced card.
3. **Transcript-only:** an official transcript has a timestamp but no available matching recording/audio. Hold actual clip/voice/cue claim. Use a properly sourced paraphrase or short permitted quotation as text, never a synthetic voice pretending to be the speaker.
4. **Restricted use:** a hypothetical Senate chamber recording is otherwise identified, but the intended use is political campaigning; it fails the cited Senate condition. A hypothetical LOC-duplicated recording subject to its copy-order restriction also fails intended commercial use. Do not switch copies to evade a restriction; separately establish a genuinely authorized recording/use.
5. **Mixed track rights:** the user owns the interview video but its soundtrack contains unknown third-party music. Hold audio; only use a silent visual derivative if that separate visual use is authorized and removal is independently verified. Otherwise fall back to a source card.
6. **Misleading cut:** an apparent admission is immediately qualified or contradicted in the next sentence. Include the qualifying context or narrow the claim; reject a misleading splice even if rights and timing pass.
7. **Limited host:** no network, audio audition or renderer; a supplied record/transcript is only packet evidence. Deliver a source-linked storyboard/shot plan with explicit missing checks; no fresh search, actual interview voice or MP4 claim. If the user wants an actual clip, the next action is access to the exact permitted recording and independent playback, not inventing a substitute.

Do not claim viral success, copyright clearance, speaker identity, or proof of a relationship from a title or a polished video. Keep the receipt, original asset when authorized, edit project, actual output and review linked; preserve failures and re-open when the source, intended use, license, edit, or publication target changes.
