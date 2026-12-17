"""GENE esports phenotype and multi-device quorum reference logic."""
from __future__ import annotations
from enum import Enum
from typing import Iterable

class Profile(str, Enum):
    MAX_FPS="max_fps"
    MAX_STABILITY="max_stability"
    MAX_FOCUS="max_focus"
    MAX_BATTERY="max_battery"
    TRAINING="training"
    ROAD="road"

class DevicePeer:
    def __init__(self, device_id: str, body: str, authenticated: bool,
                 last_seen_seconds_ago: int, tournament_ready: bool = False):
        self.device_id = device_id
        self.body = body
        self.authenticated = authenticated
        self.last_seen_seconds_ago = last_seen_seconds_ago
        self.tournament_ready = tournament_ready

def eligible_quorum(peers: Iterable[DevicePeer], now_window_seconds: int = 30):
    fresh=[p for p in peers if p.authenticated and 0 <= p.last_seen_seconds_ago <= now_window_seconds and p.body in {"pc","phone","watch"}]
    bodies={p.body for p in fresh}
    ids=tuple(sorted({p.device_id for p in fresh}))
    return len(bodies)>=2, ids

def select_phenotype(requested: str, peers: Iterable[DevicePeer], *, match_confirmed_by_user: bool=False):
    try:
        profile=Profile(requested)
    except ValueError as exc:
        raise ValueError(f"Unknown GENE phenotype: {requested}") from exc
    quorum, device_ids=eligible_quorum(peers)
    tournament=profile in {Profile.MAX_FPS,Profile.MAX_STABILITY,Profile.MAX_FOCUS}
    if tournament and not match_confirmed_by_user:
        return {"status":"confirmation_required","profile":profile.value,"reason":"A user-confirmed match is required before tournament restrictions activate.","quorum":quorum,"devices":list(device_ids)}
    state="colony_tournament" if tournament and quorum else ("solo_tournament" if tournament else "single_phenotype")
    policies={
      Profile.MAX_FPS:{"goal":"maximize_performance_within_thermal_and_power_limits","background_updates":"pause","notifications":"allowlist_only","frame_pacing_priority":"high"},
      Profile.MAX_STABILITY:{"goal":"minimize_frame_time_variance","background_updates":"pause","notifications":"allowlist_only","frame_pacing_priority":"highest"},
      Profile.MAX_FOCUS:{"goal":"reduce_interruptions","background_updates":"pause","notifications":"critical_allowlist_only","frame_pacing_priority":"normal"},
      Profile.MAX_BATTERY:{"goal":"extend_runtime","background_updates":"defer","notifications":"normal","frame_pacing_priority":"balanced"},
      Profile.TRAINING:{"goal":"collect_opt_in_session_metrics_and_compare_configs","background_updates":"defer_noncritical","notifications":"normal","frame_pacing_priority":"balanced"},
      Profile.ROAD:{"goal":"connectivity_and_battery_balance","background_updates":"defer","notifications":"normal","frame_pacing_priority":"balanced"},
    }
    return {"status":"proposed","profile":profile.value,"state":state,"quorum":quorum,"devices":list(device_ids),"policy":policies[profile],"requires_user_approval":True,"safety_invariants":["never_disable_thermal_protection","never_disable_security_updates_permanently","never_suppress_emergency_or_user_allowlisted_alerts","never_overclock_outside_vendor_limits"]}
