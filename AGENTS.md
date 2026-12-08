# Oria One Pager Claude Skills

The two skills under `skills/` read local JSON and print Markdown. Each skill ships its own standard-library Python scripts and references. Keep their two copies of `one_pager.py` identical so each skill can be installed on its own.

Keep decisions and sources tied to explicit input. Preserve unknown evidence, recorded limitations and unresolved blockers. Use synthetic data for checks, examples, and issues.

Edit `.github/readme-layout.json` for README changes and `.github/community.json` for community metadata. Keep hosted Oria product claims tied to its official documentation and check the preview scene against the synthetic CLI outputs.

Run the suite from the repository root.

```sh
python3 -B -m unittest discover -s tests
python3 -B .github/scripts/validate_repo.py
```

See the [verification guide](tests/README.md) for exact-output cases and live skill receipts.
