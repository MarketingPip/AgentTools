# 14. Frequent errors and support

> Section 14 of the Layerz modeling guide, version 1.5.0, copied verbatim by `scripts/build-plugin-skills.ts`. The formula language is `formula-spec://reference` (inline: `layerz_get_conventions { include_formula_spec: true }`).

The errors agents meet most, each with the write that passes:

- **`UNKNOWN_FORMAT`.** `format` names an entry of the catalog: `default`, `integer`, `decimal_2`, `percent`, `percent_2`, `multiple`, `currency`, `currency_2`, `date` (the full list is in `format-spec://reference`). `number` reads as `default`. Any other name is declared in the same batch, through the `meta` op `formats`.
- **Timeline bounds are dates.** `"yearly": { "start": "2026-01-01", "end": "2030-12-31" }`. A bare year or month is completed to the first day of a start and the last day of an end.
- **`text`, `chart`, `kpi` and `mini_table` live in a dashboard**, never in a section. A comment on a line is its `note`; a comment on the model is its FINANCE.md.
- **A branch that already holds a source's rows** is refreshed, not written twice: `layerz_import_branch` with `replace_source_id` for a new version of a file, `replace: true` to wipe and rewrite the branch, `merge: true` to upsert cell by cell.
- **Two lines with the same name.** A mapping rule or an entry that targets a name shared by several items is refused: target the `uid`, read from `layerz_read`.
- **`GRANULARITY_UNAVAILABLE`.** `granularity` is one of the model's active timelines (`model.timelines` in `layerz_read`); leaving it out returns the default grain.
- **FINANCE.md opens with a YAML front matter** (`---`, the keys, `---`), then the Markdown body.

Two tools are the support desk, neither counted as an AI action:

- `layerz_help { question }` searches the public documentation and its FAQ for a question about Layerz itself: plans and AI actions, sharing, connectors, Excel import and export, limits, privacy. Its passages carry the page to cite. A question about the user's own model is answered by reading the model, not by this tool.
- `layerz_send_feedback { kind, title, body }` sends a report to the Layerz team when the user asks for it, or agrees to it after a tool failed in a way the steps above do not explain (`INTERNAL`, `EXPORT_INTEGRITY`, a wrong figure, a missing function): `kind` `bug`, `idea` or `question`, the `model_id` and the `tool` concerned, the error message as received. Say that the team answers by email. One report per problem.
