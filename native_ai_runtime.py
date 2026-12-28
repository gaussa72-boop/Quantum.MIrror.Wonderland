"""Small, deterministic runtime controllers shipped with generated ASTRALIS projects."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any
import random

@dataclass
class NPCController:
    profile: dict[str, Any]
    state: str = "idle"
    memory: dict[str, Any] = field(default_factory=dict)

    def update(self, context: dict[str, Any]) -> dict[str, Any]:
        trust = int(context.get("trust", self.profile.get("relationship", {}).get("trust", 0)))
        threat = int(context.get("threat_level", 0))
        helped = bool(context.get("player_helped", self.memory.get("player_helped", False)))
        betrayed = bool(context.get("player_betrayed", self.memory.get("player_betrayed", False)))
        self.memory.update({k:v for k,v in context.items() if k in {"last_shared_event","district_event","player_helped","player_betrayed"}})
        if betrayed or threat >= 9:
            self.state = "flee" if self.profile.get("personality") in {"wary","paranoid"} else "alert"
        elif helped or trust >= 20:
            self.state = "assist"
        elif threat >= 6:
            self.state = "avoid"
        elif context.get("player_nearby"):
            self.state = "converse" if trust >= 0 else "observe"
        else:
            self.state = "idle"
        return {"npc_id":self.profile.get("id"),"state":self.state,"memory":dict(self.memory),
                "dialogue_context":{"personality":self.profile.get("personality"),"motivation":self.profile.get("motivation"),"last_event":self.memory.get("last_shared_event")}}

@dataclass
class BossController:
    profile: dict[str, Any]
    phase_index: int = 0
    memory: dict[str, Any] = field(default_factory=dict)

    def update(self, encounter: dict[str, Any]) -> dict[str, Any]:
        phases = self.profile.get("encounter_phases") or self.profile.get("phases") or []
        if not phases:
            return {"boss_id":self.profile.get("id"),"phase":None,"action":"idle"}
        player_health = max(0, min(100, int(encounter.get("player_health", 100))))
        arena_pressure = max(0, min(100, int(encounter.get("arena_pressure", 0))))
        player_pattern = str(encounter.get("repeated_player_pattern", "unknown"))[:60]
        self.memory["last_player_pattern"] = player_pattern
        self.memory["encounters_seen"] = int(self.memory.get("encounters_seen", 0)) + 1
        if player_health <= 25 or arena_pressure >= 80:
            self.phase_index = min(len(phases)-1, max(self.phase_index, len(phases)-1))
        elif encounter.get("phase_transition"):
            self.phase_index = min(self.phase_index+1, len(phases)-1)
        phase = phases[self.phase_index]
        return {"boss_id":self.profile.get("id"),"phase":phase.get("name", phase.get("phase")),
                "behavior":phase.get("behavior", phase.get("rule")),
                "telegraph":phase.get("telegraph","clear visual and audio warning"),
                "adaptation":"bounded and telegraphed; repeated patterns may change positioning, never remove counterplay",
                "memory":dict(self.memory)}

def create_npc_controller(profile: dict[str, Any]) -> NPCController:
    return NPCController(profile=profile)

def create_boss_controller(profile: dict[str, Any]) -> BossController:
    return BossController(profile=profile)
