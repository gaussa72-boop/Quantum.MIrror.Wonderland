"""Procedural, local-first dark open-world game content generator.

Produces original fictional content data, NPC state machines, boss archetypes,
world regions, event tables, cinematic briefs and engine-neutral manifests.
No hosted model calls, copyrighted franchise assets, or graphic gore.
"""
from __future__ import annotations
import hashlib, json, random, re
from datetime import datetime, timezone

MASKS = ["Porcelain Warden", "Ash Crown", "The Hollow Choir", "Glass Stag", "Black Lantern", "Ivory Grin"]
HORN_FORMS = ["split antlers", "spiral crown", "back-swept obsidian horns", "broken halo horns", "branching bone silhouette"]
MATERIALS = ["charred ceramic", "oxidized brass", "smoked glass", "ash-veined stone", "blackened steel", "cracked ivory-like resin"]
MOTIFS = ["moth wings", "clockwork ribs", "thorn lattice", "shattered stained glass", "eclipse geometry", "carrion flowers"]
BOSS_ROLES = ["The Bellkeeper", "The Pale Marshal", "The Orchard Widow", "The Choir Surgeon", "The Red Archivist", "The Last Witness"]
PERSONALITIES = ["wary", "protective", "opportunistic", "curious", "vengeful", "empathetic", "paranoid", "stoic"]
BIOMES = ["flooded financial quarter", "neon market labyrinth", "abandoned rail cathedral", "ash garden suburbs", "industrial waterfront", "sealed civic underground"]
WEATHER = ["acid-free black rain", "electrical storm", "ashen snowfall", "dense coastal fog", "red dusk", "clear moonlit night"]
EVENTS = ["district blackout", "evacuation convoy", "false emergency broadcast", "rooftop signal flare", "moving safehouse", "rival faction summit", "power-grid restoration", "sealed-gate discovery"]

def _slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:48] or "dark-realm"

def _seed(prompt, seed=None):
    if seed is None:
        return random.SystemRandom().randrange(1, 2**63)
    raw = str(seed)
    return int(hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16], 16)

def _unique(rng, values, n):
    return [rng.choice(values) for _ in range(n)]

def generate_dark_realm(prompt: str, kind: str = "game", seed=None, quality="4k_ultra"):
    rng = random.Random(_seed(prompt, seed))
    project = _slug(" ".join(prompt.split()[:7]))
    zones = []
    for i in range(8):
        zones.append({
            "id": f"district-{i+1:02d}", "name": f"{rng.choice(['Saint','Old','New','Cinder','Eclipse','North','Velvet','Crown'])} {rng.choice(['Mercy','Vesper','Orison','Hollow','Ash','Harbor','Garden','Cross'])}",
            "biome": rng.choice(BIOMES), "weather_profile": rng.choice(WEATHER),
            "threat_level": rng.randint(1,10), "landmarks": _unique(rng, ["clock tower","submerged plaza","broadcast spire","rail depot","glass conservatory","sealed courthouse","rooftop shrine","power station"], 3),
            "dynamic_routes": [f"route-{i+1}-{j+1}" for j in range(2)],
            "secrets": [f"environmental clue {i+1}.{j+1}" for j in range(2)],
            "encounter_tables": {"patrol": ["scout","sentinel","rival survivor"], "anomaly": ["signal echo","power surge","moving shadow"]}
        })
    factions = []
    for name, ethic in [("Civic Remnant","protect civilians"),("Night Relay","control information"),("Ash Covenant","seek transformation"),("Free Districts","preserve autonomy")]:
        factions.append({"name":name,"ethic":ethic,"trust":rng.randint(-20,30),"allies":[],"rivals":[],"reaction_rules":["remember player aid","react to district reputation","change patrol density after major events"]})
    npcs = []
    for i in range(24):
        trait = rng.choice(PERSONALITIES)
        npcs.append({
            "id":f"npc-{i+1:03d}","name":f"{rng.choice(['Mara','Elias','Noor','Ivo','Sera','Tomas','Ari','Vera','Jonas','Mina'])} {rng.choice(['Vale','Mercer','Ashdown','Cross','Voss','Reed','Sol'])}",
            "role":rng.choice(["medic","mechanic","informant","district guide","merchant","watch volunteer","archivist","faction envoy"]),
            "personality":trait,"motivation":rng.choice(["find a missing relative","protect a safehouse","recover a memory","restore power","expose a faction lie","earn passage out"]),
            "memory_slots":["first_meeting","player_helped","player_betrayed","last_shared_event"],
            "relationship":{"trust":rng.randint(-10,35),"fear":rng.randint(0,20),"respect":rng.randint(0,20)},\n            "late_game_form":{"horns":rng.choice(HORN_FORMS),"spirit_motif":rng.choice(MOTIFS),"surface":rng.choice(MATERIALS),"awakening_trigger":"final transformation arc world flag"},
            "dialogue_policy":{"contextual_greeting":True,"remember_quest_outcomes":True,"topics":["local danger","faction news","personal history","available services"]},
            "ai_state_machine":{"states":["idle","observe","converse","assist","avoid","flee","alert"],"transitions":{"idle":["observe","converse"],"observe":["converse","avoid","alert"],"converse":["assist","avoid","idle"],"assist":["idle","alert"],"avoid":["flee","observe"],"flee":["idle"],"alert":["flee","assist"]},"decision_inputs":["threat_level","relationship","faction_standing","recent_events","needs"]}
        })
    bosses = []
    for i in range(6):
        bosses.append({
            "id":f"pursuer-{i+1:02d}","title":rng.choice(BOSS_ROLES),"identity_seed":rng.randrange(10**9),
            "silhouette":{"mask":rng.choice(MASKS),"horns":rng.choice(HORN_FORMS),"surface":rng.choice(MATERIALS),"motif":rng.choice(MOTIFS),"palette":_unique(rng,["bone white","oil violet","ember amber","cold teal","iron grey","wine red"],3)},
            "personality":rng.choice(["methodical","ritualistic","deceptive","territorial","reactive","patient"]),
            "signature_behavior":rng.choice(["tracks sound cues","repositions after line-of-sight breaks","uses decoy signals","guards a changing territory","adapts to repeated player tactics","withdraws to summon support"]),\n            "hunter_archetype":rng.choice(["relentless stalker","ritualistic pursuer","silent ambusher","territorial masked hunter","deceptive signal-maker","adaptive arena duelist"]),
            "encounter_phases":[
                {"phase":1,"name":"The Omen","behavior":"observe, test distance, establish arena rules","telegraph":"distinct audio and environmental cue"},
                {"phase":2,"name":"The Pursuit","behavior":"rotate between pressure, repositioning and summoned hazards","telegraph":"arena lighting and readable animation"},
                {"phase":3,"name":"The Reckoning","behavior":"change movement pattern and expose a temporary vulnerability","telegraph":"unique silhouette and sound motif"}
            ],
            "ai_profile":{"planner":"utility-scored finite-state controller","memory":["player movement preference","recently used abilities","arena hazards triggered"],"adaptation":"bounded encounter adaptation; every attack has a readable telegraph","difficulty_scaling":["reaction window","support count","arena hazard frequency"]},
            "arena":{"district_id":f"district-{(i%8)+1:02d}","dynamic_layout":True,"environmental_interactions":["breakable lights","moving cover","power switches"]},
            "cinematic":{"intro_shot":"slow silhouette reveal with environmental sound motif","transition":"non-graphic transformation montage using light, particles and costume geometry","outro":"character-specific final image and music sting"}
        })
    final_boss = {
        "id":"collective-devil-final","title":"The Collective Devil","identity_seed":rng.randrange(10**9),
        "design_variation":{"horn_architecture":rng.choice(HORN_FORMS),"mask_fusion":_unique(rng,MASKS,3),"body_material":rng.choice(MATERIALS),"spirit_motif":rng.choice(MOTIFS),"color_story":_unique(rng,["eclipse gold","abyss violet","frost silver","ember red","spectral cyan"],3)},
        "lore":"A composite entity formed from the unresolved choices and faction memories of this generated playthrough.",
        "phases":[{"name":"Convergence","rule":"echoes motifs from prior pursuers"},{"name":"Many Voices","rule":"switches between distinct readable behavior profiles"},{"name":"One Will","rule":"final arena pattern is derived from player choices and world-state flags"}],
        "ai":{"director":"phase-aware utility planner","personality_blend":"weighted from defeated pursuer profiles","memory_inputs":["bosses_defeated","districts_saved","faction_promises","npc_bonds"],"fairness":"bounded adaptation; no unavoidable attacks"},
        "cinematic":{"opening":"district-scale convergence shot","midpoint":"individual spirit motifs orbit and combine into a unique silhouette","finale":"world-state-dependent quiet aftermath"}
    }
    events = [{"id":f"event-{i+1:02d}","type":rng.choice(EVENTS),"district_id":f"district-{rng.randrange(1,9):02d}","trigger":"time window, player action or faction pressure","variants":["low intensity","escalated","resolved"],"consequences":["district reputation","NPC schedule changes","new route or quest flag"]} for i in range(18)]
    quests = [{"id":f"quest-{i+1:02d}","title":f"{rng.choice(['A Signal in','The Last Light of','Whispers Beneath','A Debt at'])} {zones[i%8]['name']}","giver_npc":npcs[i]['id'],"objectives":["investigate a clue","make a faction choice","resolve a local crisis"],"branch_flags":[f"quest_{i+1}_aid",f"quest_{i+1}_truth"],"outcomes":["peaceful resolution","faction alignment","district consequence"]} for i in range(12)]
    cinematic_beats = [{"id":f"cinematic-{i+1:02d}","trigger":f"quest or boss milestone {i+1}","shot_list":["establishing wide shot","character close-up","environmental insert","transition to playable control"],"render_intent":{"resolution":"4K target","lighting":"volumetric cinematic lighting","materials":"physically based material specification","animation":"bespoke character motion","note":"production target only; requires original assets and a renderer"}} for i in range(10)]
    world = {
        "schema":"astralis.dark-realm.v1","project":project,"kind":kind,"prompt":prompt,
        "seed":_seed(prompt,seed),"generated_at":datetime.now(timezone.utc).isoformat(),
        "content_rating_note":"Fictional mature survival-horror themes; stylized, non-graphic combat presentation.",
        "quality_target":quality,"world":{"districts":zones,"factions":factions,"dynamic_world_rules":["events change by time and faction pressure","routes open or close based on world flags","NPC schedules respond to danger and player choices"]},
        "characters":{"npcs":npcs,"pursuer_bosses":bosses,"final_boss":final_boss},
        "events":events,
        "narrative":{"main_arc":"survive the citywide night, uncover the origin of the broadcasts, and decide the fate of the districts","quests":quests,"cinematics":cinematic_beats,\n            "transformation_arc":[{"stage":1,"name":"The Curfew Breaks","world_effect":"district rules and faction patrols shift"},{"stage":2,"name":"The Masked Hunt","world_effect":"pursuer bosses emerge and NPC schedules become unstable"},{"stage":3,"name":"The Horned Awakening","world_effect":"surviving NPCs and factions reveal individual horned spirit forms"},{"stage":4,"name":"The Collective Convergence","world_effect":"the final entity combines motifs from prior boss encounters"}],\n            "stylized_melee_combat":{"classes":["short blade","ceremonial dagger","curved dueling blade","spirit-forged hand blade"],"presentation":"fictional, non-graphic action with readable parry, dodge, stagger and disarm windows"}},
        "systems":{"npc_ai":"individual state-machine profiles with relationship memory slots","boss_ai":"telegraphed finite-state encounters with bounded adaptation","world_director":"seeded event scheduler and faction pressure","map_generation":"district graph with route variants and landmark anchors","combat":"fictional, stylized action rules; no real-world weapon construction detail"},
        "dlc_hooks":[{"id":f"expansion-{i+1}","unlock":"post-campaign world flag","content":["new district","new faction storyline","new boss identity seed","new NPC schedules","new cinematic beats"]} for i in range(3)],
        "mod_api":{"schema":"astralis.mod.v1","hooks":["on_world_tick","on_district_enter","on_npc_interaction","on_quest_resolved","on_boss_phase"],"permissions":["content_only","npc_dialogue","world_events"],"sandboxed":True}
    }
    return world
