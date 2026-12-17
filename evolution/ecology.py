"""GENE ecology policy primitives: safe reference logic, not kernel controls.

All outputs are proposals. A native GENE runtime must enforce capabilities,
sandbox isolation, signed packages, resource accounting and durable rollback.
"""
from __future__ import annotations
from copy import deepcopy
from typing import Any

PROFILES = {
    "work": {"ui": "calm", "power": "balanced", "notifications": "scheduled", "experimentation": "low"},
    "gaming": {"ui": "low_latency", "power": "performance_bounded", "notifications": "allowlist", "experimentation": "low"},
    "tournament": {"ui": "locked", "power": "stable_performance", "notifications": "critical_allowlist", "experimentation": "off"},
    "road": {"ui": "compact", "power": "battery_aware", "notifications": "normal", "experimentation": "low"},
    "rest": {"ui": "relaxed", "power": "quiet", "notifications": "sleep_schedule", "experimentation": "off"},
    "training": {"ui": "analytics", "power": "balanced", "notifications": "normal", "experimentation": "sandbox_only"},
}

PROTECTED_CAPABILITIES = {
    "kernel", "boot", "secure_boot", "defender", "identity", "permissions",
    "emergency_alerts", "thermal_guard", "user_data",
}

def express_genes(genome: dict, context: str) -> dict:
    """Return a context phenotype without editing the immutable genome."""
    if context not in PROFILES:
        raise ValueError("Unknown GENE context")
    return {"genome_version": genome.get("schema_version"), "context": context,
            "expression": deepcopy(PROFILES[context]), "genome_mutated": False}

def quarantine_gene(package: dict, trusted_signer: bool, supported_abi: str) -> dict:
    """Imported genes remain inert until all validation and owner approval."""
    if not isinstance(package, dict) or not package.get("gene_id") or not package.get("abi"):
        raise ValueError("Malformed gene package")
    caps = package.get("capabilities", [])
    if not isinstance(caps, list) or any(c in PROTECTED_CAPABILITIES for c in caps):
        return {"status": "rejected", "reason": "protected_capability"}
    if not trusted_signer or package.get("abi") != supported_abi:
        return {"status": "quarantined", "reason": "signature_or_abi_unverified",
                "executable": False, "requires_owner_approval": True}
    return {"status": "quarantined", "reason": "validation_required",
            "executable": False, "requires_owner_approval": True,
            "gene_id": package["gene_id"]}

def metabolic_budget(requests: dict, capacity: dict, priorities: dict) -> dict:
    """Deterministic proportional admission by priority; never deletes data."""
    result = {}
    for resource, limit in capacity.items():
        if isinstance(limit, bool) or not isinstance(limit, (int, float)) or limit < 0:
            raise ValueError("Invalid resource capacity")
        consumers = []
        for module, reqs in requests.items():
            amount = reqs.get(resource, 0)
            if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount < 0:
                raise ValueError("Invalid resource request")
            if amount:
                consumers.append((module, amount, priorities.get(module, 0)))
        consumers.sort(key=lambda x: (-x[2], x[0]))
        remaining = limit
        allocations = {}
        for module, amount, _priority in consumers:
            granted = min(amount, remaining)
            allocations[module] = {"requested": amount, "granted": granted,
                                   "throttled": granted < amount}
            remaining -= granted
        result[resource] = {"capacity": limit, "allocations": allocations,
                            "unallocated": remaining}
    return result

def fossilize_module(module_id: str, module: dict, protected_ids: set[str]) -> dict:
    """Archive metadata/config only; never erase user data or protected modules."""
    if module_id in protected_ids or module.get("red_list", False):
        return {"status": "protected", "module_id": module_id}
    return {"status": "fossilized", "module_id": module_id,
            "snapshot": deepcopy(module), "user_data_deleted": False,
            "restore_requires_validation": True}

def symbiogenesis(parent_modules: list[dict], proposed_id: str) -> dict:
    """Describe a composite module; parents remain intact until explicit migration."""
    if len(parent_modules) < 2 or not proposed_id:
        raise ValueError("Symbiogenesis needs at least two parents and a new ID")
    parents = [p.get("id") for p in parent_modules]
    if any(not isinstance(p, str) or not p for p in parents) or len(set(parents)) != len(parents):
        raise ValueError("Parent module IDs must be unique")
    return {"status": "candidate", "id": proposed_id, "parents": parents,
            "capabilities": sorted({c for p in parent_modules for c in p.get("capabilities", [])}),
            "parents_modified": False, "requires_sandbox_and_owner_approval": True}

def pareto_front(candidates: list[dict], maximize: tuple[str, ...],
                 minimize: tuple[str, ...]) -> list[dict]:
    """Return non-dominated candidates; no universal scalar 'best OS'."""
    keys = maximize + minimize
    if not keys:
        raise ValueError("At least one fitness dimension is required")
    for item in candidates:
        for key in keys:
            value = item.get(key)
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"Missing numeric fitness metric: {key}")
    def dominates(a: dict, b: dict) -> bool:
        no_worse = all(a[k] >= b[k] for k in maximize) and all(a[k] <= b[k] for k in minimize)
        strictly_better = any(a[k] > b[k] for k in maximize) or any(a[k] < b[k] for k in minimize)
        return no_worse and strictly_better
    return [deepcopy(c) for c in candidates
            if not any(dominates(other, c) for other in candidates if other is not c)]

def dream_candidate(candidate: dict, sandbox_passed: bool, regression_free: bool) -> dict:
    """Dream-cycle output is a recommendation only, never a live mutation."""
    approved = bool(sandbox_passed and regression_free)
    return {"candidate_id": candidate.get("id"), "status": "ready_for_review" if approved else "rejected",
            "sandbox_passed": bool(sandbox_passed), "regression_free": bool(regression_free),
            "auto_applied": False, "requires_owner_approval": True}

def weekly_hormesis_plan(last_run_days_ago: int, device_idle: bool,
                         plugged_in: bool, user_enabled: bool) -> dict:
    if last_run_days_ago < 0:
        raise ValueError("Invalid last-run age")
    run = bool(user_enabled and device_idle and plugged_in and last_run_days_ago >= 7)
    return {"status": "scheduled" if run else "deferred",
            "tests": ["memory_integrity", "network_quality", "storage_health"],
            "stress_level": "bounded_non_destructive",
            "never_stress_test": ["battery_to_empty", "thermal_limits", "user_data"],
            "run_now": run}

def immune_decision(signature: str, known_bad_signatures: set[str]) -> dict:
    if not signature:
        raise ValueError("Failure signature is required")
    known = signature in known_bad_signatures
    return {"decision": "quarantine_and_rollback" if known else "isolate_and_test",
            "known_failure": known, "auto_disable_security": False}
