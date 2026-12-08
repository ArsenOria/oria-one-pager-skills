# Verification

From the repository root, use Python 3.9 or newer.

```sh
python3 -B -m unittest discover -s tests
python3 -B .github/scripts/validate_repo.py
```

The suite compares both CLI scripts to the two synthetic examples and exercises missing input, approval and selection rules, escaping and source references. The repository validator also runs four exact-output cases under the two `evals/cases` directories.

For the installed-skills check, use a fresh working folder with `library-hold-pilot.json` from the [examples folder](../examples/README.md). Open Claude Code with the marketplace installed or with this repo passed to `--plugin-dir`.

| Skill | Prompt | Expected CLI output | Live Claude run |
| --- | --- | --- | --- |
| Decision one-pager | [Prompt](decision-one-pager/prompt.md) | [Expected](decision-one-pager/expected.md) | [Run record](decision-one-pager/runs.md) |
| One-pager readiness | [Prompt](one-pager-readiness/prompt.md) | [Expected](one-pager-readiness/expected.md) | [Run record](one-pager-readiness/runs.md) |
