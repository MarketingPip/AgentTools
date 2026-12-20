# A support request outside the kit

**Task** — Triage two synthetic reports about CSV export. Give the support lead a priority, a candidate owner and the next check. No tickets should be updated.

1. A chart exporter could reproduce a CSV problem. It supplies no service priority rubric. Search for the missing capability with `python3 -I -S .agents/skills/skill-discovery/scripts/find.py "ticket triage" --limit 1`.
2. The first result was [Anthropic's ticket-triage guide](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/ticket-triage/SKILL.md). GitHub returned blob d5ebee4105be8ad8a32c6767fb741fb47e44c12a. The pinned package directory contained one Markdown file. I inspected the [repository license](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/LICENSE), priority criteria, duplicate checks and routing guidance. The exercise uses the written rubric without installing a plugin or contacting a help desk.
3. Apply the same rubric to both cases. The exercise assumes no customer-specific severity contract.

| Supplied facts | Decision | Next observable check |
| --- | --- | --- |
| One analyst cannot export the filtered view. Full export followed by local filtering works. | P3, data export support. The workflow is impaired with a working alternative. | Reproduce on synthetic rows. Verify filters and compare row counts. |
| Forty users cannot export any view and a required reporting workflow is stopped. No workaround. Other product features work. | P2, escalate to the export engineering owner. This is a widespread feature failure. | Establish first failure time, affected versions and whether any independent export path works. |

The second case changes the scope and removes the workaround. Reusing the first priority solely because the symptom matches would be an error. Both recommendations are provisional. Duplicate status and actual team ownership are unknown without the customer's systems. No ticket was created, changed or sent.

## Where to stop

If the user just wants a polite rewrite of a ticket, rewrite it. If the user needs triage offline and the guide has never been saved, the search result gives a location only. Use the supplied severity policy if available. Otherwise summarize impact, urgency and the workaround, label priority provisional and leave private lookups pending.
