# GTA-6.Apokalypsemod — Engine-Paketinventar

Diese Projektzuordnung wurde anhand des vom Nutzer gelieferten Engine-ZIP erstellt. Sie dokumentiert die vorhandenen Quelldateien, ohne fehlende Laufzeit-Assets oder Builds zu behaupten.

## Enthaltene Engine-Artefakte

| Pfad im ZIP | Inhalt |
|---|---|
| `quantum.manifest.json` | Engine-Manifest und Zielkonfiguration |
| `runtime/native_ai_runtime.py` | lokale NPC-/Boss-Zustandslogik |
| `world/astralis_world.json` | generierte Welt- und Bezirksdaten |
| `ai/npc_profiles.json` | NPC-Profile |
| `ai/pursuer_boss_profiles.json` | Verfolger-Bossprofile |
| `ai/final_boss_profile.json` | Profil des finalen Bosses |
| `events/world_event_table.json` | dynamische Weltereignisse |
| `cinematics/sequence_briefs.json` | Sequenz- und Cinematic-Briefings |
| `mods/mod_api.json` | Mod-API-Metadaten |
| `design/GAME_BIBLE.md` | Design-Bibel |
| `Source/QuantumGeneratedGame/QuantumGeneratedGame.Build.cs` | minimales Unreal-Modul-Buildgerüst |
| `Source/QuantumGeneratedGame/QuantumGeneratedGame.cpp` | minimales Unreal-Modul-Quellgerüst |

## Abgrenzung

Das Paket enthält strukturierte Daten und ein minimales C++-Modulgerüst. Es enthält keine vollständige Unreal-Projektdatei, keine nachgewiesenen 3D-Modelle/Animationen/Audioassets, keine fertige macOS-App und keinen erfolgreichen Build. Die Render-Webseite nutzt die vorhandene Quantum Game Engine API zur erneuten Generierung von Projektgerüsten und die registrierte ASTRALIS-Föderation zur Anzeige der Engine-Verbindungen.

## Optimierungsworkflow

1. Produktionsbrief auf der Render-Webseite aktualisieren.
2. Lokalen Optimierungsagenten ausführen und priorisierte Vorschläge prüfen.
3. Gewünschte Änderungen in den Brief übernehmen.
4. Über Quantum Game Engine ein neues Web-, Unreal-, Godot- oder Unity-Projektgerüst erzeugen.
5. Engine-Build, Laufzeittests, Performance und Accessibility getrennt validieren.
