# GTA-6.Apokalypsemod — ASTRALIS Production Workspace

This project is an original open-world survival-horror DLC concept and production workspace. It is not an official GTA or The Purge product and must not reuse protected characters, maps, assets, names, music, or missions.

## Live workspace
- `/apocalypsemod.html` — project generation and optimization workspace
- `/studio` — Quantum Game Studio
- `/game_engine_ai.html` — ASTRALIS engine federation
- `/api/game-engines/federation` — registered engine catalog
- `/api/game-engines/health` — health probes for registered engines

## Current functionality
- Generates DLC/game/mod scaffolds through the existing local Quantum Game Engine API.
- Supports a custom seed and Web, Unreal, Godot, and Unity project targets.
- Runs local rule-based optimization analysis and presents prioritized suggestions.
- Reads the existing ASTRALIS federation registry and displays engine health probe results.

## Integration boundary
The federation registry currently registers Quantum Mirror, Quantum KI Ultra Pro V2, KI Game Mod, THE LORD, LICHTKRIEGER, Dark Wonderland, Neuroforge and ULTIMA. Remote projects are health-checked or linked according to their registered adapter. A registry entry is not proof that remote generation is being invoked. Only adapters with verified API contracts should be called for generation. The optimization helper is deterministic local planning logic, not a trained foundation model.

## Production limitations
Generated output is a project scaffold/data package, not a finished AAA game. No native macOS build, full Unreal project, 4K cinematic render, photorealistic asset pack, or successful target-device performance result is implied.
