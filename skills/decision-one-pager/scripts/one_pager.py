"""Parse a decision pack, preserve its sources, and identify readiness gaps."""

import argparse
from dataclasses import dataclass
from datetime import date
import html
import json
from pathlib import Path
import re
from typing import Optional, Tuple


ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,47}")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
MARKDOWN = str.maketrans({char: "\\" + char for char in "\\`*_{}[]()!#+.-|~"})
CONTEXT_FIELDS = (
    ("objective", "Objective"),
    ("context", "Context"),
    ("ask", "Decision requested"),
    ("decision_owner", "Decision owner"),
    ("decide_by", "Decision due"),
)


@dataclass(frozen=True)
class Evidence:
    id: str
    statement: str
    source: Optional[str]


@dataclass(frozen=True)
class Option:
    id: str
    label: str
    description: str
    evidence_ids: Tuple[str, ...]


@dataclass(frozen=True)
class Blocker:
    id: str
    description: str
    status: str


@dataclass(frozen=True)
class Limitation:
    id: str
    description: str


@dataclass(frozen=True)
class Pack:
    project: str
    objective: Optional[str]
    context: Optional[str]
    ask: Optional[str]
    decision_owner: Optional[str]
    decide_by: Optional[str]
    decision_mode: str
    recommendation: Optional[str]
    options: Tuple[Option, ...]
    evidence: Tuple[Evidence, ...]
    blockers: Tuple[Blocker, ...]
    limitations: Tuple[Limitation, ...]


def literal(value):
    """Render supplied text without interpreting its markup."""
    return html.escape(value, quote=False).translate(MARKDOWN)


def ref(value):
    return f"`{value}`"


def object_fields(value, label, required, optional=()):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    missing = set(required) - value.keys()
    if missing:
        raise ValueError(f"{label} is missing: {', '.join(sorted(missing))}")
    if value.keys() - set(required) - set(optional):
        raise ValueError(f"{label} contains unknown fields")
    return value


def line(value, label, *, optional=False):
    if optional and value is None:
        return None
    if not isinstance(value, str) or not value.isprintable() or not value.strip():
        raise ValueError(f"{label} must be nonempty, printable, single-line text")
    return value.strip()


def identifier(value, label):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValueError(f"{label} must use 1–48 ASCII letters, digits, hyphens or underscores")
    return value


def read_date(value):
    if value is None:
        return None
    if isinstance(value, str) and DATE.fullmatch(value):
        try:
            return date.fromisoformat(value).isoformat()
        except ValueError:
            pass
    raise ValueError("decide_by must be a valid YYYY-MM-DD date or null")


def array(value, label):
    if not isinstance(value, list):
        raise ValueError(f"{label} must be an array")
    return value


def rows(value, label, reader):
    result = {}
    for number, item in enumerate(array(value, label), start=1):
        field = f"{label} row {number}"
        record = reader(item, field)
        if record.id in result:
            raise ValueError(f"{field} repeats an ID")
        result[record.id] = record
    return tuple(result.values())


def read_option(value, label):
    row = object_fields(value, label, ("id", "label", "description", "evidence_ids"))
    refs = tuple(identifier(item, f"{label} evidence ID") for item in array(row["evidence_ids"], f"{label} evidence_ids"))
    if len(set(refs)) != len(refs):
        raise ValueError(f"{label} repeats an evidence ID")
    return Option(identifier(row["id"], f"{label} id"), line(row["label"], f"{label} label"),
                  line(row["description"], f"{label} description"), refs)


def read_evidence(value, label):
    row = object_fields(value, label, ("id", "statement", "source"))
    return Evidence(identifier(row["id"], f"{label} id"), line(row["statement"], f"{label} statement"),
                    line(row["source"], f"{label} source", optional=True))


def read_blocker(value, label):
    row = object_fields(value, label, ("id", "description", "status"))
    if row["status"] not in ("open", "resolved"):
        raise ValueError(f"{label} status must be open or resolved")
    return Blocker(identifier(row["id"], f"{label} id"), line(row["description"], f"{label} description"), row["status"])


def read_limitation(value, label):
    row = object_fields(value, label, ("id", "description"))
    return Limitation(identifier(row["id"], f"{label} id"), line(row["description"], f"{label} description"))


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("input contains a duplicate JSON key")
        result[key] = value
    return result


def nonstandard_constant(_):
    raise ValueError("input contains a nonfinite number")


def read_json(path):
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        raise ValueError("input must be a readable UTF-8 file") from None
    try:
        return json.loads(raw, object_pairs_hook=unique_keys, parse_constant=nonstandard_constant)
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid JSON at line {error.lineno}, column {error.colno}") from None
    except RecursionError:
        raise ValueError("input JSON is nested too deeply") from None


def load(path):
    required = ("project", "objective", "context", "ask", "decision_owner", "decide_by",
                "recommendation", "options", "evidence", "blockers")
    row = object_fields(read_json(path), "pack", required, ("limitations", "decision_mode"))
    mode = row.get("decision_mode", "approval")
    if mode not in ("approval", "selection"):
        raise ValueError("decision_mode must be approval or selection")
    return Pack(
        line(row["project"], "project"),
        line(row["objective"], "objective", optional=True),
        line(row["context"], "context", optional=True),
        line(row["ask"], "ask", optional=True),
        line(row["decision_owner"], "decision_owner", optional=True),
        read_date(row["decide_by"]),
        mode,
        None if row["recommendation"] is None else identifier(row["recommendation"], "recommendation"),
        rows(row["options"], "options", read_option),
        rows(row["evidence"], "evidence", read_evidence),
        rows(row["blockers"], "blockers", read_blocker),
        rows(row.get("limitations", []), "limitations", read_limitation),
    )


def evidence_reference(id_value, evidence_by_id):
    record = evidence_by_id.get(id_value)
    if record is None:
        return f"{ref(id_value)} (record missing)"
    if record.source is None:
        return f"{ref(id_value)} (source missing)"
    return ref(id_value)


def issues(pack):
    result = []
    for field, label in CONTEXT_FIELDS:
        if getattr(pack, field) is None:
            result.append(f"**{label}** is missing.")
    option_ids = {option.id for option in pack.options}
    if not option_ids:
        result.append("**Options** are missing.")
    elif pack.decision_mode == "selection" and len(option_ids) < 2:
        result.append("Selection requires at least two supplied options.")
    if pack.recommendation is None and pack.decision_mode == "approval":
        result.append("**Authored recommendation** is missing for the approval request.")
    elif pack.recommendation is not None and pack.recommendation not in option_ids:
        result.append(f"Authored recommendation {ref(pack.recommendation)} refers to a missing option.")

    evidence_by_id = {item.id: item for item in pack.evidence}
    for option in pack.options:
        if not option.evidence_ids:
            result.append(f"Option {ref(option.id)} has no evidence references.")
        for id_value in option.evidence_ids:
            record = evidence_by_id.get(id_value)
            if record is None:
                result.append(f"Option {ref(option.id)} references missing evidence {ref(id_value)}.")
            elif record.source is None:
                result.append(f"Option {ref(option.id)} cites {ref(id_value)} without a source.")
    for blocker in pack.blockers:
        if blocker.status == "open":
            result.append(f"Blocker {ref(blocker.id)} remains open: {literal(blocker.description)}")
    return result


def command(description, render):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("input", help="Path to the supplied one-pager JSON")
    args = parser.parse_args()
    try:
        pack = load(args.input)
    except ValueError as error:
        parser.exit(2, f"Error: {error}\n")
    print(render(pack))
