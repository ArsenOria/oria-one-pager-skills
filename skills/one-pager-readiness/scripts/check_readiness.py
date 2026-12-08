"""Check whether a supplied one-pager has enough documented support for review."""

from one_pager import command, issues, literal, ref


def render(pack):
    gaps = issues(pack)
    count = len(gaps)
    status = f"Hold for review · {count} open {'item' if count == 1 else 'items'}" if count else "Ready for review"
    lines = [f"# One-pager readiness: {literal(pack.project)}", "", f"**Decision type:** {pack.decision_mode.title()}",
             f"**{status}**", "", "## Review items", ""]
    lines.extend(f"- {item}" for item in gaps)
    if not gaps:
        lines.append("No open review items in the supplied pack.")
    if pack.limitations:
        lines.extend(["", "## Disclosed limitations", ""])
        lines.extend(f"- {ref(item.id)}: {literal(item.description)}" for item in pack.limitations)
    lines.extend(["", "This check covers completeness and source references. Confirm the evidence and decision with the accountable owner."])
    return "\n".join(lines)


if __name__ == "__main__":
    command(__doc__, render)
