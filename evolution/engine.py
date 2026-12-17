#!/usr/bin/env python3
"""MAX Evolution: local, consent-based and reversible configuration adaptation."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GENOME = ROOT / "genome" / "core.gen"
STATE = ROOT / "genome" / "state.json"
HISTORY = ROOT / "genome" / "mutations.log"

# Only cosmetic/user-facing traits may be adapted by this prototype.
# Security, permissions, kernel, boot, radio and update policy are never mutable.
ALLOWED_TRAITS = {
    "ui.launcher": {
        "grid_columns": ("int", 3, 5),
        "icon_size_dp": ("int", 40, 64),
        "animation": ("enum", ("none", "spring", "fade")),
        "camera_shortcut": ("bool",),
        "calendar_widget_pinned": ("bool",),
    },
    "power.profile": {
        "profile": ("enum", ("performance", "balanced", "battery_saver")),
        "background_preload": ("bool",),
    },
}
PROTECTED_MODULES = {
    "defender.policy", "security", "permissions", "kernel", "boot",
    "radio", "verified_boot", "ota.security",
}


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return copy.deepcopy(default)
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def atomic_write(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2, sort_keys=True)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise


def validate_usage(usage: dict) -> tuple[dict, dict]:
    if not isinstance(usage, dict):
        raise ValueError("Usage input must be a JSON object")
    result = {}
    for key in ("launch_counts", "widget_opens"):
        raw = usage.get(key, {})
        if not isinstance(raw, dict):
            raise ValueError(f"{key} must be an object of category counters")
        clean = {}
        for name, value in raw.items():
            if not isinstance(name, str) or not name or len(name) > 40:
                raise ValueError(f"Invalid category in {key}")
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                raise ValueError(f"Counter {key}.{name} must be a non-negative integer")
            clean[name] = value
        result[key] = clean
    return result["launch_counts"], result["widget_opens"]


def propose(genome: dict, usage: dict) -> dict:
    """Create at most two explainable proposals from aggregate category counters."""
    launches, widgets = validate_usage(usage)
    traits = genome["modules"]["ui.launcher"]["traits"]
    total = sum(launches.values())
    suggestions = []

    camera = launches.get("camera", 0)
    if total and camera / total >= 0.20 and not traits.get("camera_shortcut", False):
        suggestions.append({
            "module": "ui.launcher",
            "trait": "camera_shortcut",
            "from": False,
            "to": True,
            "reason": "Camera represents at least 20% of categorized launches.",
        })

    calendar = widgets.get("calendar", 0)
    notes = widgets.get("notes", 0)
    if calendar >= 5 and calendar > notes * 2 and not traits.get("calendar_widget_pinned", False):
        suggestions.append({
            "module": "ui.launcher",
            "trait": "calendar_widget_pinned",
            "from": False,
            "to": True,
            "reason": "Calendar widget usage is more than twice notes usage.",
        })

    return {
        "id": str(uuid.uuid4()),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "pending_approval",
        "suggestions": suggestions[:2],
        "telemetry_summary": {
            "launch_events": total,
            "widget_categories": sorted(widgets),
        },
    }


def validate_value(module: str, trait: str, value: Any) -> None:
    if module in PROTECTED_MODULES or module not in ALLOWED_TRAITS:
        raise ValueError(f"Mutation blocked for protected or unknown module: {module}")
    if trait not in ALLOWED_TRAITS[module]:
        raise ValueError(f"Trait is not mutable: {module}.{trait}")
    rule = ALLOWED_TRAITS[module][trait]
    kind = rule[0]
    if kind == "int":
        if isinstance(value, bool) or not isinstance(value, int) or not rule[1] <= value <= rule[2]:
            raise ValueError(f"Value outside allowed range for {module}.{trait}")
    elif kind == "bool":
        if not isinstance(value, bool):
            raise ValueError(f"{module}.{trait} must be boolean")
    elif kind == "enum" and value not in rule[1]:
        raise ValueError(f"Value is not allow-listed for {module}.{trait}")


def apply(genome: dict, proposal: dict) -> dict:
    if proposal.get("status") != "pending_approval":
        raise ValueError("Only a pending proposal can be approved")
    suggestions = proposal.get("suggestions")
    if not isinstance(suggestions, list) or len(suggestions) > 2:
        raise ValueError("Proposal exceeds the mutation limit")
    updated = copy.deepcopy(genome)
    for item in suggestions:
        if not isinstance(item, dict):
            raise ValueError("Malformed mutation entry")
        module, trait, value = item.get("module"), item.get("trait"), item.get("to")
        validate_value(module, trait, value)
        updated["modules"][module]["traits"][trait] = value
    return updated


def append_history(entry: dict) -> None:
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    # O_APPEND keeps each JSONL record as one append operation.
    data = (json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    fd = os.open(HISTORY, os.O_CREAT | os.O_APPEND | os.O_WRONLY, 0o600)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)


def initial_state(genome: dict) -> dict:
    return {"current": copy.deepcopy(genome), "previous": None, "pending": None}


def main() -> int:
    parser = argparse.ArgumentParser(description="MAX Evolution safe local adaptation engine")
    parser.add_argument("command", choices=("status", "propose", "approve", "reject", "rollback"))
    parser.add_argument("--usage", type=Path, help="Local aggregate counters JSON")
    parser.add_argument("--consent", action="store_true", help="Confirm that the owner opted in to this local usage analysis")
    args = parser.parse_args()

    genome = load_json(GENOME, {})
    state = load_json(STATE, initial_state(genome))

    if args.command == "status":
        current = state.get("current", genome)
        print(json.dumps({
            "system": genome.get("system"),
            "telemetry_mode": "manual_local_input_only",
            "pending_proposal": bool(state.get("pending")),
            "current_traits": {
                name: module.get("traits", {})
                for name, module in current.get("modules", {}).items()
            },
            "rollback_available": state.get("previous") is not None,
        }, ensure_ascii=False, indent=2))
        return 0

    if args.command == "propose":
        if not args.consent:
            parser.error("Usage analysis requires explicit --consent from the device owner")
        if not args.usage:
            parser.error("--usage is required with --consent")
        if state.get("pending"):
            parser.error("A proposal is already pending; approve or reject it first")
        usage = load_json(args.usage, {})
        proposal = propose(state.get("current", genome), usage)
        state["pending"] = proposal
        atomic_write(STATE, state)
        print(json.dumps(proposal, ensure_ascii=False, indent=2))
        return 0

    if args.command == "approve":
        pending = state.get("pending")
        if not pending:
            parser.error("No pending proposal")
        updated = apply(state.get("current", genome), pending)
        before = state.get("current", genome)
        state["previous"] = before
        state["current"] = updated
        approved = copy.deepcopy(pending)
        approved["status"] = "approved"
        approved["genome_sha256"] = hashlib.sha256(
            json.dumps(updated, sort_keys=True).encode("utf-8")
        ).hexdigest()
        state["pending"] = None
        append_history(approved)
        atomic_write(STATE, state)
        print("Approved configuration saved. No system binaries or privileged settings were changed.")
        return 0

    if args.command == "reject":
        pending = state.get("pending")
        if not pending:
            parser.error("No pending proposal")
        rejected = copy.deepcopy(pending)
        rejected["status"] = "rejected"
        append_history(rejected)
        state["pending"] = None
        atomic_write(STATE, state)
        print("Proposal rejected; current configuration unchanged.")
        return 0

    if args.command == "rollback":
        previous = state.get("previous")
        if previous is None:
            parser.error("No previous genome snapshot is available")
        current = state.get("current", genome)
        state["current"] = previous
        state["previous"] = current
        append_history({
            "id": str(uuid.uuid4()),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "status": "rollback",
        })
        atomic_write(STATE, state)
        print("Configuration rolled back to the previous snapshot.")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
