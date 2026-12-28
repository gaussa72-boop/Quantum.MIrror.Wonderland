# Astralis / ULTIMA AI Game Studio Federation

Status: architecture and integration contract committed; engine runtime implementation and production builds are not yet verified.

## Goal
Provide one reusable, engine-agnostic system for character-specific AI NPCs, player voice/text interaction, agent-driven world/quest proposals, complete game/mod/DLC production pipelines, per-game community reports, and transparent product valuation.

## Canonical integration target
Quantum.MIrror.Wonderland is the canonical Python Game Studio and orchestration backend. KI-Game-Mod and QUANTUM-MIRROR-DARK-WONDERLAND remain source/history and standalone clients. Engine-specific projects connect through versioned adapters; do not copy credentials or silently overwrite project-specific logic.

## Feature modules
1. NPC Agent Runtime
   - Stable character_id, persona, goals, knowledge boundaries, relationship state, episodic memory, current context and allowed actions.
   - Text chat and optional microphone input; speech-to-text and text-to-speech are provider adapters, not hard-coded assumptions.
   - Player-visible consent/mic state, mute/stop controls, rate limits, moderation, memory controls and per-world save isolation.
   - NPCs may propose actions; the game simulation validates movement, combat, inventory, economy and quest state before execution.
2. Narrative & World Director
   - Agents can propose quests, dialogue, encounters, factions, events, map changes and level updates.
   - Every proposal is structured, versioned, seeded where deterministic output is required, and validated against game rules, asset budgets and world bounds.
   - Changes enter a preview/review queue; live world mutation requires an explicit game policy or player/administrator approval.
3. Production Studio
   - User prompt -> design brief -> requirements -> narrative bible -> world/map plan -> assets manifest -> gameplay systems -> code/assets generation -> build -> automated tests -> playable package.
   - Output targets: full game, expansion/DLC, mod, single-player cheat/mod profile, patch/update.
   - Engine adapters: Web/Canvas, Godot, Unity and Unreal. Each adapter declares supported features and build requirements.
   - Generated source is untrusted: sandbox builds, dependency/license checks, static analysis, tests and signing before distribution. Never execute arbitrary generated code in the web process.
4. Per-game Forum Publisher
   - Each game owns its own forum namespace and post templates.
   - Publish a report containing title, concept, genre, feature list, world/map summary, NPC/quest overview, screenshots/build links, version, known limitations and changelog.
   - Draft first; user/admin approval before public posting. Keep moderation, reporting and edit history.
5. Quality, valuation & offer
   - Score completeness, playability, stability, performance, accessibility, originality, content depth and asset/license provenance.
   - Estimate production cost and indicative market value as a range with explicit assumptions and confidence; never present an automated estimate as a guaranteed sale price.
   - Offer purchase only after a real playable build, rights review, platform compatibility check, store listing, payment provider and refund/tax rules are configured.

## Suggested API contract
- POST /api/game-studio/projects
- POST /api/game-studio/generate/plan
- POST /api/game-studio/generate/build
- GET  /api/game-studio/jobs/{job_id}
- GET  /api/game-studio/builds/{build_id}
- POST /api/game-studio/npc/{character_id}/dialogue
- POST /api/game-studio/npc/{character_id}/voice-session
- POST /api/game-studio/world/proposals
- POST /api/game-studio/world/proposals/{proposal_id}/approve
- POST /api/game-studio/reports/draft
- POST /api/game-studio/reports/{report_id}/publish
- GET  /api/game-studio/valuation/{build_id}

All routes require authenticated project/user context, schema validation, authorization, quotas, audit logs and job status reporting. Long generation/build tasks run asynchronously.

## Engine adapter contract
Each engine adapter implements: describe_capabilities(), import_project(), validate_assets(), apply_content_package(), build_target(), run_smoke_tests(), export_artifact(). Unsupported capabilities must be reported rather than simulated.

## UI buttons
- NPC: Talk / Microphone / Stop / Character dossier
- World: Generate proposal / Preview / Approve / Roll back
- Studio: Generate plan / Generate game / Build / Test / Package
- Publishing: Draft forum report / Preview / Publish
- Store: Quality report / Value estimate / Create offer

## Security and integrity boundaries
- Support offline and single-player cheat/mod tools only where the game owner permits them. Do not bypass third-party anti-cheat, manipulate online economies, steal accounts, or evade platform protections.
- Voice capture is opt-in and visibly active; do not record in the background.
- Store only necessary memory, provide reset/export controls, and separate player save data by game and account.
- Do not claim AAA/GTA-scale parity from generated code or a browser preview. A production-quality game also needs original art/audio, animation, level design, optimization, QA, accessibility, platform certification and sustained human review.

## Rollout
Phase 1: canonical backend contracts, NPC profiles/memory, dialogue endpoint, proposal queue and per-game report drafts.
Phase 2: microphone/STT/TTS providers, runtime UI buttons and engine adapters.
Phase 3: asynchronous full production pipeline, build/test workers, asset/license validation and packaging.
Phase 4: quality scoring, valuation, store offers and forum publishing.
Phase 5: per-engine integration, performance profiling, release builds and deployment verification.

## Verification checklist
A feature is complete only after: unit tests, integration tests, engine-specific smoke test, permission/security review, a playable artifact, and a verified deployment URL/build identifier.
