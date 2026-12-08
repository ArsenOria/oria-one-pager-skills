# Decision one-pager examples

| Scenario | JSON | One-pager | Readiness |
| --- | --- | --- | --- |
| Fictional library requests pilot approval with one open staffing blocker | [Library pack](library-hold-pilot.json) | [Library one-pager](library-one-pager.md) | [Library readiness](library-readiness.md) |
| Fictional studio asks the decision owner to choose between two sourced slots | [Workshop pack](workshop-slots.json) | [Workshop one-pager](workshop-one-pager.md) | [Workshop readiness](workshop-readiness.md) |

The [library records](library-records.md) provide the fictional source notes behind the preview. The workshop source locators refer to fictional booking records.

Run [build_one_pager.py](../skills/decision-one-pager/scripts/build_one_pager.py) and [check_readiness.py](../skills/one-pager-readiness/scripts/check_readiness.py) against the library pack from the repository root to reproduce the library output. Replace the filename with `examples/workshop-slots.json` to run the selection example. The example reports use the requested approval or selection mode from the input.

The isolated Claude runs recorded the [one-pager response](real-run-decision-one-pager.md) and [readiness response](real-run-one-pager-readiness.md) for the library example. [Run prompts and checks](../tests/README.md)
