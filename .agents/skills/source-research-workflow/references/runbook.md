# Research dossier runbook

## Choose tools based on the record and access

| Need | Use | Check |
| --- | --- | --- |
| Find a record or counterevidence | Available web search (Google/Bing or an agent search connector), catalog search, or publisher's own search. Try `"exact entity" "contract number" site:agency.example`, local-language terms, spelling variants and dates. | Search result is a lead, not evidence. Open the original and check context; record queries and the pages actually examined. |
| Official history, a transaction or a proceeding | Issuing agency register, court docket/judgment, legislature minutes, company filings such as [SEC EDGAR](https://www.sec.gov/search-filings), issuer release. For academic work start with [Crossref metadata](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) to find the DOI, then read the work and corrections. | Distinguish indictment, testimony, ruling, payment record and press release. Record who asserted what and whether the source can establish it. |
| Long PDF or scanned document | Native PDF viewer and Find; installed Poppler: `pdfinfo file.pdf`, `pdftotext -layout file.pdf file.txt`; for a scan, use permitted OCR (e.g. [OCRmyPDF](https://ocrmypdf.readthedocs.io/)) and compare important text against the original page image. | Cite printed page and PDF index if different. OCR can misread names or dates. Don't send sensitive files to external OCR. |
| Moved or changed page | Try [Wayback Machine](https://web.archive.org/) and the issuing institution's archive. If saving a permitted file locally, record retrieval time and `sha256sum file.pdf` (PowerShell: `Get-FileHash file.pdf -Algorithm SHA256`). | Preserve stable URL, capture date and an excerpt locator. A capture date isn't a publication or event date. Don't treat missing captures as proof of deletion. |
| Packet-only, low disk, or no executable tools | Read supplied records directly with viewer/connector; use local text Find or `rg -n -i` if installed. Work from authorized excerpts when full downloads don't fit. | Say “packet-only” and what couldn't be checked. Don't invent links, private access, or search you didn't perform. |

## Make findings auditable

1. **Set boundaries.** Specify entities, time window, working hypothesis, what would falsify it, and the deliverables. Preserve different spellings without merging identities. Do not expand to relatives or private individuals solely by association.
2. **Capture, normalize, verify.** Give every record an ID. Record source date plus separate event date, author/custodian, locator, exact narrowly relevant evidence, and provenance group. Trace both a favorable and contradictory lead. Prefer source types with independent original observations. List missing records separately.
3. **Build the relationship map.** Make one row per edge with `from,to,edge_type,event_date,claim_id,status,source_id,locator`. Separate “invited,” “attended,” “introduced,” “paid” and “alleged.” An exact name alone does not prove identity; a refused invitation does not prove attendance. Save the source and limits even when no edge is warranted.
4. **Close each claim.** Use `documented`, `attributed`, `disputed`, or `not established` in a real dossier. Give a replicable next query/case number for consequential unknowns. If the request includes video, attach a citation/crop ID per shot, label reenactments, and verify rights and privacy before applying the [production workflow](../../production-studio/SKILL.md). A script is not a rendered video.
5. **Verify and hand off.** Reopen pivotal sources and confirm every locator actually supports that particular wording. Ask a fresh reviewer to try disproving the strongest claim from the ledger, if authorized and useful. Save a human-facing dossier plus source and query log. Don't claim the research was exhaustive if scoped to a packet.

**Worked micro-example:** Register R1 §3 shows two organizations on the same agenda. R2 §7 claims they signed a contract; R3 §2 reprints R2. Report the shared agenda from R1 and one attributed contract allegation from R2. R3 is no extra corroboration. Seek the signed instrument or procurement decision; until then, no documented contract. Use the [dossier template](../assets/dossier.md) to preserve all three records and the distinction.

## Tool-call examples (adapt only to tools your runner actually exposes)

- **Web search tool**: input `{"query":"\"North Ferry\" \"award\" site:agency.example"}` illustrates a query shape, not a universal API or real domain. Use your connector's declared parameters. Open the relevant issuing-agency result, then search within that document for the ID or exact name. Record the URL and paragraph, not just the returned snippet.
- **Native browser**: search or navigate to the record, run Find for the record number, inspect the surrounding paragraph/table and page heading, then copy a stable link and locator. Don't assume browser or login is available; use the task's supplied packet if no authorized route exists.
- **Local terminal**: `command -v pdftotext rg` checks tool paths. With reviewed inputs, `pdftotext -f 3 -l 3 -layout ruling.pdf - | rg -n -i 'contract|award'` checks PDF page 3. If only `pdftotext` is installed, read its output directly. Open the page visually for multi-column text, handwriting or critical OCR.
- **No tools**: quote only from the packet, e.g. “R2:1, interview-a,” and explicitly say no live search or external corroboration was run.

For timelines, tag a proposed date as **proposed**, not an occurrence. If an invitation is documented but its issue date is not, leave the invitation event date unknown rather than substituting either the scheduled meeting date or web publication date. Only attach locators relevant to the precise claim; an unrelated record is not evidence just because it is from the same case.
