"""Native deterministic AI-style planner used by ASTRALIS without external model APIs."""
from datetime import datetime, timezone
import re

GENRES = {
    "rpg": ("Rollenspiel", ["Charakterentwicklung", "Quests", "Ausrüstung", "Dialogentscheidungen"]),
    "shooter": ("Action", ["Bewegung", "Trefferlogik", "Gegnerwellen", "Deckung"]),
    "strategy": ("Strategie", ["Ressourcen", "Einheiten", "Gebietslogik", "Gegner-KI"]),
    "racing": ("Rennspiel", ["Fahrphysik", "Strecken", "Rundenzeiten", "KI-Fahrer"]),
    "platformer": ("Platformer", ["Bewegung", "Sprünge", "Kollisionen", "Levelabschnitte"]),
}

def analyze_game_task(task, persona="ASTRALIS native game architect"):
    clean = re.sub(r"\\s+", " ", str(task)).strip()
    low = clean.lower()
    genre = next((v for k, v in GENRES.items() if k in low), ("Interaktive Erfahrung", ["Steuerung", "Interaktion", "Progression", "Feedback"]))
    platforms = [p for p in ("web", "godot", "unity", "unreal") if p in low] or ["web"]
    systems = [s for s in ("multiplayer", "open world", "crafting", "inventory", "boss", "npc", "quest", "save", "co-op") if s in low]
    if not systems:
        systems = ["Spielerschleife", "Weltinteraktion", "Progression"]
    answer = (
        f"ASTRALIS – lokaler Entwurfsagent\\n\\nAuftrag: {clean[:1800]}\\n\\n"
        f"Erkannter Schwerpunkt: {genre[0]}\\nZielplattform(en): {', '.join(platforms)}\\n"
        f"Basissysteme: {', '.join(genre[1])}\\nErweiterte Systeme: {', '.join(systems)}\\n\\n"
        "Produktionsschritte:\\n1. Konzept und Kern-Spielschleife festlegen.\\n"
        "2. Spielsysteme als getrennte, testbare Module definieren.\\n"
        "3. Welt-, Quest-, NPC-, Kampf- und Inventardaten erzeugen.\\n"
        "4. Originale Platzhalter-Assets und Szenenstruktur anlegen.\\n"
        "5. Build, Laufzeittests, Performance und Barrierefreiheit prüfen.\\n\\n"
        "Grenze: Dieser lokale Agent erstellt strukturierte Entwürfe und regelbasierte Projektgerüste. "
        "Er ist kein trainiertes Foundation Model und erzeugt keine fotorealistischen AAA-Assets. "
        "Für echte Laufzeit-Builds werden die jeweilige Engine und ein Build-Runner benötigt."
    )
    return {"answer":answer,"genre":genre[0],"platforms":platforms,"systems":systems,
            "created_at":datetime.now(timezone.utc).isoformat(),"agent":persona}
