"""Build a concise decision one-pager from supplied project inputs."""

from one_pager import command, evidence_reference, literal, ref


def display(value):
    return literal(value) if value is not None else "Not supplied"


def render(pack):
    lines = [
        f"# Decision one-pager: {literal(pack.project)}",
        "",
        f"**Decision type:** {pack.decision_mode.title()}",
        f"**Decision requested:** {display(pack.ask)}",
        f"**Decision owner:** {display(pack.decision_owner)}",
        f"**Decision due:** {pack.decide_by or 'Not supplied'}",
        "",
        "## Objective and context",
        "",
        f"**Objective:** {display(pack.objective)}",
        f"**Context:** {display(pack.context)}",
        "",
        "## Options and recommendation",
        "",
    ]
    evidence_by_id = {item.id: item for item in pack.evidence}
    for option in pack.options:
        refs = ", ".join(evidence_reference(id_value, evidence_by_id) for id_value in option.evidence_ids)
        lines.append(f"- {ref(option.id)} **{literal(option.label)}** — {literal(option.description)} Evidence: {refs or 'Not supplied'}")
    if not pack.options:
        lines.append("No options supplied.")
    option_by_id = {option.id: option for option in pack.options}
    if pack.recommendation is None:
        recommendation = "Not supplied"
    elif pack.recommendation not in option_by_id:
        recommendation = f"{ref(pack.recommendation)} (option record missing)"
    else:
        recommendation = f"{ref(pack.recommendation)} {literal(option_by_id[pack.recommendation].label)}"
    lines.extend(["", f"**Authored recommendation:** {recommendation}", "", "## Evidence cited by options", ""])

    referenced = {ref for option in pack.options for ref in option.evidence_ids}
    for item in pack.evidence:
        if item.id in referenced:
            if item.source is None:
                lines.append(f"- {ref(item.id)} Source not supplied.")
            else:
                lines.append(f"- {ref(item.id)} {literal(item.statement)} — {literal(item.source)}")
    if not referenced.intersection(evidence_by_id):
        lines.append("No cited evidence records supplied.")
    lines.extend(["", "## Blockers and limitations", ""])
    open_blockers = [item for item in pack.blockers if item.status == "open"]
    for item in open_blockers:
        lines.append(f"- Open blocker {ref(item.id)}: {literal(item.description)}")
    for item in pack.limitations:
        lines.append(f"- Limitation {ref(item.id)}: {literal(item.description)}")
    if not (open_blockers or pack.limitations):
        lines.append("No open blockers or limitations supplied.")
    return "\n".join(lines)


if __name__ == "__main__":
    command(__doc__, render)
