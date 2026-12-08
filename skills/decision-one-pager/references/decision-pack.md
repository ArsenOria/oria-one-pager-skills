# Decision pack format

Each skill reads one UTF-8 JSON object. Use plain, printable single-line text for each field. Keep IDs stable across revisions. IDs use 1–48 ASCII letters, digits, hyphens or underscores and start with a letter or digit.

| Field | Supply |
| --- | --- |
| `project` | Project label. |
| `objective`, `context`, `ask`, `decision_owner` | Authored objective, contextual summary, decision requested and owner. Use `null` to record a gap. |
| `decide_by` | An explicit `YYYY-MM-DD` decision date, or `null`. |
| `decision_mode` | Optional. Select `approval` to request approval of an authored recommendation, or `selection` to compare at least two supplied options. Omit for `approval`. |
| `recommendation` | An existing option ID if the author recorded a recommendation, or `null`. |
| `options` | Ordered array of `{id, label, description, evidence_ids}` records. `evidence_ids` is an array of IDs. |
| `evidence` | Array of `{id, statement, source}` records. Use a descriptive source locator, such as a survey question or report row. Use `null` when the source is missing. |
| `blockers` | Array of `{id, description, status}` records. Use `open` or `resolved`. |
| `limitations` | Optional array of `{id, description}` records. |

Use an empty array when you have no records for an array field. Keep evidence locators specific enough for a reviewer to find the original. The brief follows the order of the supplied options and lists only their referenced evidence. An unknown evidence ID stays visible as missing. For an evidence record with no source, the brief displays its ID with a missing-source label and omits the evidence statement.

The readiness policy asks for the decision context, owner and date, plus cited evidence for each option. Approval requires an existing authored recommendation. Selection asks for two or more options and allows a blank recommendation. Every option evidence reference must resolve to a record with a source. Open blockers hold readiness. Disclosed limitations remain visible for review. A status of ready describes structural completeness for human review.

The two scripts read the JSON input locally and print Markdown. Position each evidence locator next to its statement and review the original source for accuracy. Printed page length depends on the output layout.

## Sources

- [Northern Ireland Audit Office Board Effectiveness Guide, Annex 5](https://www.niauditoffice.gov.uk/publications/html-document/niao-board-effectiveness-good-practice-guide-2022) covers concise decision requests, relevant context, recommendations and supporting links.
- [Atlassian Project Poster](https://www.atlassian.com/team-playbook/plays/project-poster) covers the project problem, options and knowledge gaps.
