<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - One Pager Examples Claude Skills</h1>

<p align="center">Turn supplied decision inputs into a sourced one-pager and check its readiness with two open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="A decision one-pager for a fictional library pilot and its readiness report show one open staffing blocker. An illustrative Oria slide presents the supplied recommendation and supporting survey."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Build a sourced decision one-pager from supplied options | ✅ | ✅ |
| Flag missing decision details, evidence and open blockers | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the local skills to prepare and check the Markdown one-pager. Give the reviewed brief to Oria when you want to design and export a slide. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** Record what needs a decision, who owns it and when it is due. List the supplied options, their sources and any open blocker. Record an authored recommendation for approval requests.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method. [Billing and usage](https://www.oria.one/docs/billing/overview)

**Connected source.** The Claude skills read local JSON and print Markdown. Install the Oria connector or PowerPoint add-in separately to design a slide from the reviewed brief.

## Overview

Use a decision one-pager to give the owner a clear ask and the inputs needed to respond. The builder keeps the options, evidence and limitations traceable. The readiness check flags missing decision information, unresolved evidence references and open blockers. In the [synthetic library example](examples/library-records.md), the operations lead has two sourced options and one open staffing blocker. [NIAO Board Paper Template, Annex 5](https://www.niauditoffice.gov.uk/publications/html-document/niao-board-effectiveness-good-practice-guide-2022)

## Quick start

### Build and review the library pilot one-pager

Run both scripts from the repository root with Python 3.9 or newer.

```sh
python3 -B skills/decision-one-pager/scripts/build_one_pager.py examples/library-hold-pilot.json
python3 -B skills/one-pager-readiness/scripts/check_readiness.py examples/library-hold-pilot.json
```

[Library one-pager](examples/library-one-pager.md) · [Library readiness report](examples/library-readiness.md)

### Run the installed audit

After installing the plugin, copy the [library JSON example](examples/library-hold-pilot.json) into a working folder and open Claude Code there. Run the [one-pager prompt](tests/decision-one-pager/prompt.md) or the [readiness prompt](tests/one-pager-readiness/prompt.md). [Run records](tests/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-one-pager@oria-one-pager
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-one-pager-skills
/plugin install oria-one-pager@oria-one-pager
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-one-pager
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Decision one-pager](skills/decision-one-pager/SKILL.md) | Build a decision one-pager using the options and evidence I supplied. | Markdown brief with the ask, owner, due date, options, evidence locators and open blockers. |
| [One-pager readiness](skills/one-pager-readiness/SKILL.md) | Is this decision pack ready for human review? | Markdown report with missing decision details, missing source references and open blockers. |

## What to export

| Task | Report or file |
| --- | --- |
| Create the approval or selection brief | [Decision one-pager Markdown](examples/library-one-pager.md) |
| Check what would hold the pack for review | [Readiness report Markdown](examples/library-readiness.md) |

Supply the ask, decision owner and decision date as recorded. Keep the options and evidence IDs attached to their original source locators, and record any open blockers.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Use the [decision pack format](skills/decision-one-pager/references/decision-pack.md). The [library example](examples/library-hold-pilot.json) requests approval of an authored recommendation. The [workshop example](examples/workshop-slots.json) supplies two options for selection.

**Oria connector.** Install the official Oria connector in Claude or ChatGPT and give it the reviewed Markdown brief. Review the design before requesting editable PowerPoint export. To redesign an existing slide, open it in a supported desktop PowerPoint build with the Oria add-in. [Workflow by surface](connector/README.md)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Oria setup](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)
2. Provide the reviewed brief. Check the decision, evidence and blocker in the preview.
3. Export through the connector for an editable PowerPoint file, or insert through the add-in. PowerPoint for the web inserts the selected design as a picture. [Connection FAQ](https://www.oria.one/docs/connect/faq)

## Trust

The bundled scripts read one JSON file locally. The examples and preview use fictional projects. Review the source records and the intended recipients before sharing a brief through a hosted connector. [Oria security documentation](https://www.oria.one/docs/security/overview)

See the [security policy](.github/SECURITY.md).

## Limits

Readiness checks what the supplied JSON has recorded, including whether evidence locators are present. Verify each claim and source with the accountable owner. The brief follows the order of the authored options. Its printed length depends on the output layout.

## FAQ

<details>
<summary>What belongs in a decision one-pager?</summary>

Put the ask, the decision owner and timing near the top. Add the objective, context, options or authored recommendation, supporting sources and open blockers. [NIAO Board Paper Template, Annex 5](https://www.niauditoffice.gov.uk/publications/html-document/niao-board-effectiveness-good-practice-guide-2022)

</details>

<details>
<summary>Can I use a one-pager without a recommendation?</summary>

Use selection mode to present at least two supplied options. For an approval request, specify an existing option as the authored recommendation. [Workshop selection example](examples/workshop-one-pager.md)

</details>

<details>
<summary>What happens when an evidence ID has no source?</summary>

The option keeps the ID with a missing-source label. The evidence section omits the unsourced statement and the readiness report flags the gap.

</details>

<details>
<summary>Does the readiness report treat all limitations as blockers?</summary>

An open blocker holds readiness. A separately recorded limitation stays visible for the reader, and a resolved blocker does not gate the report. [Library readiness report](examples/library-readiness.md)

</details>

<details>
<summary>Can I turn the reviewed one-pager into an editable slide?</summary>

Give the reviewed brief to the official Oria connector in Claude or ChatGPT. Review its design and request editable PowerPoint export. The PowerPoint web add-in inserts the design as a picture. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a validation or documentation problem.

## Contributing

Include a synthetic decision pack, the review items or brief you expected, and the observed output. Run the [unit and exact-output tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria Consulting Slides Claude Skills](https://github.com/ArsenOria/oria-consulting-slides-skills) — Review the headline and source coverage of a draft consulting slide.
- [Oria Decision Matrix Claude Skills](https://github.com/ArsenOria/oria-decision-matrix-skills) — Score options with explicit weights and sensitivity scenarios.
- [Oria RAID Log Claude Skills](https://github.com/ArsenOria/oria-raid-log-skills) — Audit a project register and select issues for a decision review.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
