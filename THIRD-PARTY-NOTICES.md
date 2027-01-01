# License scope and third-party material

The root [MIT license](LICENSE) applies to original AgentTools material that MarketingPip owns or is authorized to license. It does not relicense third-party material or grant rights to hosted services, tools, data, trademarks, or linked skills. Keep any upstream notices with the material they cover.

| Material | Treatment |
| --- | --- |
| GSM8K questions and answer keys reproduced under `evals/operator/` | Preserve the [upstream MIT notice](evals/operator/LICENSE.gsm8k) and [source attribution](evals/operator/README.md). |
| CPI source snapshot and row excerpts in `.agents/skills/web-table-chart/assets/` | U.S. Bureau of Labor Statistics data, separately attributed in [the source record](.agents/skills/web-table-chart/assets/source.json); not claimed as original AgentTools material. |
| Paul Rand design suite (`.agents/skills/paul-rand-design/`, `rand-svg-logo-pipeline/`, `design-laws-and-failure-modes/`, `karpathy-ralph-casino-ux/`, `evals/paul-rand-logo/`, `docs/universal-design-framework.md`) | User-built suite ported 2026-12-31, MIT with attribution to Jared / MarketingPip. Paul Rand, Andrej Karpathy, and Geoffrey Huntley material is paraphrased/credited nominatively; no endorsement implied. Casino-effect subset merged into karpathy-ralph-casino-ux. |
| External skill indexes, package dependencies, and linked projects | References and dependency metadata only; the linked material remains under its own terms. |
| Cinematic archives and recordings, documentary source crops, and other assets or generated bundles without a verified manifest of rights | No permission is granted by this repository's MIT license. Review every included file and nested asset before redistributing. |

For a release, verify the rights and required notices for the tag's **entire source tree**, including GitHub's automatically generated source archives, not just any curated additional download. Do not tag a tree containing unverified media until it has been cleared or excluded from that release tree. Do not infer redistribution permission from a public URL, a generated artifact, or a file already present on a branch.

## Supplied agent inputs

The three root ZIPs and promptForBuild.md are preserved as supplied. The agent lab references these inputs separately from its original examples. Check upstream ownership and licenses before enabling or redistributing their contents. The offline operator and discovery bundles exclude these archives and prompt.

<!-- vm-skills-port:start -->
## Ported vm-skills (120 packages)

Verbatim ports under `.agents/skills/` from the vm-skills collection supplied 2026-12-31. Only permissively licensed units were ported; each package carries its licence text and attribution in its `LICENSE` file. "preserved" = licence text shipped in the source unit, copied verbatim. "supplied" = source declared the licence (frontmatter or short-form declaration) without full text, so the standard licence text plus an attribution note was supplied in the package `LICENSE`. The repository MIT license does not relicense these packages.

| Package | Source unit | Publisher | Licence | Licence text |
| --- | --- | --- | --- | --- |
| `2ca4e30e-frontend-design` | plugins/2ca4e30e-2482-4c94-8644-6c26adf27391:frontend-design | 2ca4e30e-2482-4c94-8644-6c26adf27391 | Apache-2.0 | preserved |
| `4af84cf1-skill-creator` | plugins/4af84cf1-fa7f-46f0-afd6-5de390facaf2:skill-creator | 4af84cf1-fa7f-46f0-afd6-5de390facaf2 | Apache-2.0 | preserved |
| `ad-budget-pacing` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ad-budget-pacing | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `ad-copy-writer` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ad-copy-writer | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `ad-waste-finder` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ad-waste-finder | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `ads-drop-diagnosis` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ads-drop-diagnosis | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `ads-results-recap` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ads-results-recap | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `agency-weekly-check` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:agency-weekly-check | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `algorithmic-art` | examples/algorithmic-art | examples | Apache-2.0 | preserved |
| `amazon-location-service` | plugins/7035295f-9e9e-4482-aad8-ca2a3049dc76:amazon-location-service | 7035295f-9e9e-4482-aad8-ca2a3049dc76 | Apache-2.0 | supplied |
| `benepass-reimbursement` | examples/benepass-reimbursement | examples | Apache-2.0 | preserved |
| `brand-guidelines` | examples/brand-guidelines | examples | Apache-2.0 | preserved |
| `bugs` | plugins/2d2b4f4c-7ddd-483a-8403-507540f53439:bugs | 2d2b4f4c-7ddd-483a-8403-507540f53439 | MIT | supplied |
| `business-plan` | plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:business-plan | a0130fe5-eb77-4ac7-a11d-810d6913d3df | MIT | supplied |
| `call-to-book` | examples/call-to-book | examples | Apache-2.0 | preserved |
| `cancel-unsubscribe` | examples/cancel-unsubscribe | examples | Apache-2.0 | preserved |
| `canvas-design` | examples/canvas-design | examples | Apache-2.0 | preserved |
| `conversion-tracking-check` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:conversion-tracking-check | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `cookie-consent-loss` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:cookie-consent-loss | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `cost-regression-check` | plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:cost-regression-check | 5e6ebeb9-e826-493d-83e8-3f5aa8ec048c | Apache-2.0 | supplied |
| `create-test-run` | plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:create-test-run | 6978446c-8216-4dd0-b3a1-b1b8e828affe | MIT | supplied |
| `deepeval` | plugins/56a5d30d-5522-43e9-8593-ce0cbcfaade6:deepeval | 56a5d30d-5522-43e9-8593-ce0cbcfaade6 | Apache-2.0 | supplied |
| `deepeval-otel` | plugins/56a5d30d-5522-43e9-8593-ce0cbcfaade6:deepeval-otel | 56a5d30d-5522-43e9-8593-ce0cbcfaade6 | Apache-2.0 | supplied |
| `deepeval-tracing` | plugins/56a5d30d-5522-43e9-8593-ce0cbcfaade6:deepeval-tracing | 56a5d30d-5522-43e9-8593-ce0cbcfaade6 | Apache-2.0 | supplied |
| `docx` | public/docx | public | Apache-2.0 | preserved |
| `drive-automation-session` | plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:drive-automation-session | 6978446c-8216-4dd0-b3a1-b1b8e828affe | MIT | supplied |
| `event-planning` | examples/event-planning | examples | Apache-2.0 | preserved |
| `examples-skill-creator` | examples/skill-creator | examples | Apache-2.0 | preserved |
| `file-expenses` | examples/file-expenses | examples | Apache-2.0 | preserved |
| `file-form` | examples/file-form | examples | Apache-2.0 | preserved |
| `financial-calculator` | examples/financial-calculator | examples | Apache-2.0 | preserved |
| `geo-campaign-consolidation` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:geo-campaign-consolidation | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `github-seo` | plugins/3a798fbc-bf6b-46e1-87f1-326295dd8a33:github-seo | 3a798fbc-bf6b-46e1-87f1-326295dd8a33 | MIT | supplied |
| `google-ads-audit` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:google-ads-audit | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `google-ads-campaign-build` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:google-ads-campaign-build | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `grocery-shopping` | examples/grocery-shopping | examples | Apache-2.0 | preserved |
| `hire-help` | examples/hire-help | examples | Apache-2.0 | preserved |
| `hz-android-2d-porting` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-android-2d-porting | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-api-upgrade` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-api-upgrade | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-immersive-designer` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-immersive-designer | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-iwsdk-webxr` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-iwsdk-webxr | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-metavrx-layout-sdk` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-metavrx-layout-sdk | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-metavrx-ui-set` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-metavrx-ui-set | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-new-project-creation` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-new-project-creation | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-perfetto-debug` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-perfetto-debug | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-platform-sdk` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-platform-sdk | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-psdk-integration` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-psdk-integration | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-quest-verify-first` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-quest-verify-first | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-react-native-expo` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-react-native-expo | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-simpleperf-debug` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-simpleperf-debug | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-spatial-sdk` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-spatial-sdk | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-store-pwa` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-store-pwa | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-store-submit` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-store-submit | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-code-review` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-code-review | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-device-readiness` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-device-readiness | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-face-tracking` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-face-tracking | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-fbx-import` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-fbx-import | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-meta-core-sdk` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-core-sdk | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-meta-interaction-sdk` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-interaction-sdk | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-meta-mixed-reality-utility-kit` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-mixed-reality-utility-kit | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-meta-movement-sdk-retargeting` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-movement-sdk-retargeting | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-meta-quest-ui` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-quest-ui | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-passthrough-camera-access` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-passthrough-camera-access | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-placement` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-placement | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-platform-sdk` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-platform-sdk | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-project-analyzer` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-project-analyzer | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-sdk-upgrade` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-sdk-upgrade | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-unity-tmp-resources` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-tmp-resources | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-vr-debug` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-vr-debug | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-xr-simulator-control` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-xr-simulator-control | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `hz-xr-simulator-install-and-configure` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-xr-simulator-install-and-configure | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `instrument-data-to-allotrope` | plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:instrument-data-to-allotrope | 4f39e9c7-9bb2-480e-982a-eb42697a160c | Apache-2.0 | preserved |
| `internal-comms` | examples/internal-comms | examples | Apache-2.0 | preserved |
| `lead-gen-conversion-goals` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:lead-gen-conversion-goals | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `learn` | examples/learn | examples | Apache-2.0 | preserved |
| `mcp-builder` | examples/mcp-builder | examples | Apache-2.0 | preserved |
| `meal-delivery` | examples/meal-delivery | examples | Apache-2.0 | preserved |
| `meshy-3d-generation` | plugins/7ede45e8-e105-4985-bc52-b89ffc29c775:meshy-3d-generation | 7ede45e8-e105-4985-bc52-b89ffc29c775 | MIT | supplied |
| `meshy-3d-printing` | plugins/7ede45e8-e105-4985-bc52-b89ffc29c775:meshy-3d-printing | 7ede45e8-e105-4985-bc52-b89ffc29c775 | MIT | supplied |
| `meshy-openclaw` | plugins/7ede45e8-e105-4985-bc52-b89ffc29c775:meshy-openclaw | 7ede45e8-e105-4985-bc52-b89ffc29c775 | MIT-0 | supplied |
| `meta-account-audit` | plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-account-audit | 9b2ee417-317b-44b9-b4e9-dc15fd9b597f | MIT | supplied |
| `meta-ads-audit` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:meta-ads-audit | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `meta-audience-overlap` | plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-audience-overlap | 9b2ee417-317b-44b9-b4e9-dc15fd9b597f | MIT | supplied |
| `meta-budget-bid-review` | plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-budget-bid-review | 9b2ee417-317b-44b9-b4e9-dc15fd9b597f | MIT | supplied |
| `meta-campaign-build` | plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-campaign-build | 9b2ee417-317b-44b9-b4e9-dc15fd9b597f | MIT | supplied |
| `meta-creative-fatigue` | plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-creative-fatigue | 9b2ee417-317b-44b9-b4e9-dc15fd9b597f | MIT | supplied |
| `meta-lead-ads` | plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-lead-ads | 9b2ee417-317b-44b9-b4e9-dc15fd9b597f | MIT | supplied |
| `meta-pixel-capi-check` | plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-pixel-capi-check | 9b2ee417-317b-44b9-b4e9-dc15fd9b597f | MIT | supplied |
| `metavr-cli` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:metavr-cli | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `monitor-test-run` | plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:monitor-test-run | 6978446c-8216-4dd0-b3a1-b1b8e828affe | MIT | supplied |
| `monthly-close` | plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:monthly-close | a0130fe5-eb77-4ac7-a11d-810d6913d3df | MIT | supplied |
| `multi-location-ads` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:multi-location-ads | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `nextflow-development` | plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:nextflow-development | 4f39e9c7-9bb2-480e-982a-eb42697a160c | Apache-2.0 | preserved |
| `offline-conversion-import` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:offline-conversion-import | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `paint` | examples/paint | examples | Apache-2.0 | preserved |
| `pdf` | public/pdf | public | Apache-2.0 | preserved |
| `phone-call-conversions` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:phone-call-conversions | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `portal` | plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:portal | 838ea114-81ae-4ed6-8120-27b5655e78b6 | Apache-2.0 | supplied |
| `pptx` | public/pptx | public | Apache-2.0 | preserved |
| `prescription-refill` | examples/prescription-refill | examples | Apache-2.0 | preserved |
| `public-frontend-design` | public/frontend-design | public | Apache-2.0 | preserved |
| `return-refund` | examples/return-refund | examples | Apache-2.0 | preserved |
| `review-and-fix` | plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:review-and-fix | a0130fe5-eb77-4ac7-a11d-810d6913d3df | MIT | supplied |
| `run-automation-suite` | plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:run-automation-suite | 6978446c-8216-4dd0-b3a1-b1b8e828affe | MIT | supplied |
| `run-interactive-session` | plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:run-interactive-session | 6978446c-8216-4dd0-b3a1-b1b8e828affe | MIT | supplied |
| `scenarios-and-cash` | plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:scenarios-and-cash | a0130fe5-eb77-4ac7-a11d-810d6913d3df | MIT | supplied |
| `scientific-problem-selection` | plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:scientific-problem-selection | 4f39e9c7-9bb2-480e-982a-eb42697a160c | Apache-2.0 | preserved |
| `scvi-tools` | plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:scvi-tools | 4f39e9c7-9bb2-480e-982a-eb42697a160c | Apache-2.0 | preserved |
| `search-terms-cleanup` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:search-terms-cleanup | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `self-hosted-llm-batch-inference` | plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:self-hosted-llm-batch-inference | 5e6ebeb9-e826-493d-83e8-3f5aa8ec048c | Apache-2.0 | supplied |
| `setup-env` | plugins/2d2b4f4c-7ddd-483a-8403-507540f53439:setup-env | 2d2b4f4c-7ddd-483a-8403-507540f53439 | MIT | supplied |
| `single-cell-rna-qc` | plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:single-cell-rna-qc | 4f39e9c7-9bb2-480e-982a-eb42697a160c | Apache-2.0 | preserved |
| `sister-sites-overlap` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:sister-sites-overlap | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `slack-gif-creator` | examples/slack-gif-creator | examples | Apache-2.0 | preserved |
| `start` | plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:start | a0130fe5-eb77-4ac7-a11d-810d6913d3df | MIT | supplied |
| `tag-manager-audit` | plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:tag-manager-audit | 56b96475-577b-4ecf-9a58-6dc5903b39e5 | MIT | supplied |
| `test-local-changes` | plugins/2d2b4f4c-7ddd-483a-8403-507540f53439:test-local-changes | 2d2b4f4c-7ddd-483a-8403-507540f53439 | MIT | supplied |
| `theme-factory` | examples/theme-factory | examples | Apache-2.0 | preserved |
| `web-artifacts-builder` | examples/web-artifacts-builder | examples | Apache-2.0 | preserved |
| `xlsx` | public/xlsx | public | Apache-2.0 | preserved |
<!-- vm-skills-port:end -->
