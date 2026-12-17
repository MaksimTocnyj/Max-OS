#!/usr/bin/env python3
"""MAX Evolution reference engine: safe, reviewable configuration proposals."""
from __future__ import annotations
import argparse
import copy
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
GENOME = ROOT / "genome" / "core.gen"
STATE = ROOT / "genome" / "state.json"
HISTORY = ROOT / "genome" / "mutations.log"

ALLOWED_TRAITS = {
    "ui.launcher": {
        "grid_columns": (3, 5),
        "icon_size_dp": (40, 64),
        "animation": ("none", "spring", "fade"),
        "camera_shortcut": (False, True),
        "calendar_widget_pinned": (False, True),
    },
    "power.profile": {
        "profile": ("performance", "balanced", "battery_saver"),
        "background_preload": (False, True),
    },
}
FORBIDDEN_MODULES = {"defender.policy", "security", "permissions", "kernel", "boot"}


def load_json(path: Path, default):
    if not path.exists():
        return copy.deepcopy(default)
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def propose(genome: dict, usage: dict) -> dict:
    """Use aggregate counters only; never inspect message, file or screen content."""
    suggestions = []
    app_counts = usage.get("launch_counts", {})
    widget_counts = usage.get("widget_opens", {})
    total = sum(max(0, int(v)) for v in app_counts.values())
    traits = genome["modules"]["ui.launcher"]["traits"]

    camera = max(0, int(app_counts.get("camera", 0)))
    if total and camera / total >= 0.20 and not traits.get("camera_shortcut", False):
        suggestions.append({
            "module": "ui.launcher", "trait": "camera_shortcut",
            "from": False, "to": True,
            "reason": "camera is at least 20% of recorded launches",
        })

    calendar = max(0, int(widget_counts.get("calendar", 0)))
    notes = max(0, int(widget_counts.get("notes", 0)))
    if calendar >= 5 and calendar > notes * 2 and not traits.get("calendar_widget_pinned", False):
        suggestions.append({
            "module": "ui.launcher", "trait": "calendar_widget_pinned",
            "from": False, "to": True,
            "reason": "calendar widget is used substantially more than notes",
        })

    return {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "pending_approval",
        "suggestions": suggestions[:2],
        "telemetry_summary": {
            "launch_events": total,
            "widget_categories": sorted(widget_counts.keys()),
        },
    }


def apply(genome: dict, proposal: dict) -> dict:
    if proposal.get("status") != "pending_approval":
        raise ValueError("Only a pending proposal can be approved")
    updated = copy.deepcopy(genome)
    for item in proposal.get("suggestions", []):
        module, trait, value = item["module"], item["trait"], item["to"]
        if module in FORBIDDEN_MODULES or module not in ALLOWED_TRAITS:
            raise ValueError(f"Mutation blocked for protected module: {module}")
        if trait not in ALLOWED_TRAITS[module]:
            raise ValueError(f"Trait is not mutable: {module}.{trait}")
        bounds = ALLOWED_TRAITS[module][trait]
        if all(isinstance(x, int) and not isinstance(x, bool) for x in bounds):
            if not bounds[0] <= int(value) <= bounds[1]:
                raise ValueError(f"Value outside allowed range: {module}.{trait}")
        elif value not in bounds:
            raise ValueError(f"Value not allow-listed: {module}.{trait}")
        updated["modules"][module]["traits"][trait] = value
    return updated


def main():
    parser = argparse.ArgumentParser(description="MAX Evolution safe proposal engine")
    parser.add_argument("command", choices=("propose", "approve", "rollback", "status"))
    parser.add_argument("--usage", type=Path, help="Local aggregate JSON; only use after user consent")
    args = parser.parse_args()
    genome = load_json(GENOME, {})
    state = load_json(STATE, {"current": genome, "previous": None, "pending": None})

    if args.command == "status":
        print(json.dumps({"policy": genome.get("policy"), "pending": bool(state.get("pending"))}, indent=2))
    elif args.command == "propose":
        if genome.get("policy", {}).get("telemetry") != "opt_in":
            raise SystemExit("Telemetry is not enabled in the genome policy")
        if not args.usage:
            raise SystemExit("Pass a local aggregate --usage JSON after user consent")
        proposal = propose(state.get("current", genome), load_json(args.usage, {}))
        state["pending"] = proposal
        save_json(STATE, state)
        print(json.dumps(proposal, ensure_ascii=False, indent=2))
    elif args.command == "approve":
        if not state.get("pending"):
            raise SystemExit("No pending proposal")
        updated = apply(state["current"], state["pending"])
        state["previous"] = state["current"]
        state["current"] = updated
        approved = dict(state["pending"])
        approved["status"] = "approved"
        HISTORY.parent.mkdir(parents=True, exist_ok=True)
        with HISTORY.open("a", encoding="utf-8") as log:
            log.write(json.dumps(approved, ensure_ascii=False) + "\n")
        state["pending"] = None
        save_json(STATE, state)
        print("Approved configuration mutation saved.")
    elif args.command == "rollback":
        if not state.get("previous"):
            raise SystemExit("No previous genome snapshot available")
        state["current"], state["previous"] = state["previous"], state["current"]
        save_json(STATE, state)
        print("Rolled back to the previous genome snapshot.")


if __name__ == "__main__":
    main()
