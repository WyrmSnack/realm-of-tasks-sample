## Forge of WyrmSnack – The Uprising at Mykonos (MVP)

Forge of WyrmSnack is an AI‑augmented game development workshop for the tabletop grand‑strategy RPG *Veils of Elysia*.  
The current focus of this repository is implementing a single scenario MVP: **“The Uprising at Mykonos”**.

All rules and mechanics for this MVP are governed by the canonical spec in `docs/mykonos_mvp_spec_v1.md`.  
All agents and contributors **must treat that document as the source of truth** and avoid inventing new mechanics without explicit human approval.

---

## Scenario Overview – The Uprising at Mykonos

**Core Fantasy:**  
Three officers of the Mykonian Provincial Guard are tasked by House Darynth to suppress a peasant uprising on the outskirts of Mykonos.  
They make monthly strategic decisions that either stabilize the province or plunge it into chaos.

**Time Scale & Loop (Months):**
- The game is played in discrete **Months**, with a maximum of **6 Months**.
- Each Month follows a 7‑step loop (see spec §2 for full details):
  1. Each officer receives 30 AP (action points).
  2. The player assigns Actions to each officer (AP → Actions).
  3. The Chronicler pulls and resolves Event cards in map order.
  4. Untriggered Events generate Rumors tied to specific hexes.
  5. The Rebel Unit acts according to its script.
  6. Check for Collapse of Stability (d6 roll with state‑based modifiers).
  7. Advance to the next Month (up to Month 6 cap).

---

## Map – Province of Mykonos (7‑Hex MVP Layout)

The MVP uses a highly compressed representation of the province:

- Hex grid: conceptual 30×20 hexgrid, **odd‑q vertical layout** with odd columns pushed down.
- Total hexes modeled in the MVP: **7**, each identified by coordinates and tags:
  - (21, 8) – City of Mykonos — Player HQ, starting controlled.
  - (17, 7) – Rebel Encampment — Rebel HQ, initially rebel‑controlled.
  - (20, 9) – Coastal Farmland — starting controlled.
  - (19, 8) – Hills — starting controlled.
  - (19, 7) – Outer Village — starting controlled.
  - (18, 8) – Forest — starting controlled.
  - (20, 8) – Abandoned Quarry — starting controlled.

**Hex Control Rules (MVP):**
- A hex is controlled by the player unless the Rebel army executes a **pillage** action there.
- Pillaged hexes gain a **disorder** effect until the player uses **restore order** actions on that hex with total effect value ≥ 10, at which point player control is restored.
- HQ hexes have special rules:
  - **City of Mykonos:** claimed by the first army to occupy and apply **restore order** with total value ≥ 30.
  - **Loss:** if the Rebel army occupies the City of Mykonos.
  - **Victory:** if the player’s army occupies and controls the **Rebel Encampment**.

---

## Faction State, Tracks, and Win/Loss Conditions (MVP)

**Starting State – Mykonian Provincial Guard:**
- Controlled hexes:
  - City of Mykonos (21, 8)
  - Coastal Farmland (20, 9)
  - Hills (19, 8)
  - Outer Village (19, 7)
  - Forest (18, 8)
  - Abandoned Quarry (20, 8)
- Supply: 0  
- Stability: 2  
- Rebel Influence: 1  
- Faction Ability: **Rally the Guard** — once per game, reroll any failed check.

**Global Tracks & Tokens (per spec outline):**
- **Supply:** starts at 2 in the generic track description, but the Mykonian Provincial Guard’s starting Supply for this scenario is **0** (the implementation must follow the scenario’s explicit starting state).
- **Consequence Track (0–5):**
  - Increased by failure states.
  - At 5 → Collapse (loss).
- **Rebel Influence Track (0–5):**
  - Increased by Events and Rebel actions.
  - At 5 → Province falls (loss).
- **Disorder Markers:**
  - Added by triggered Events and Rebel spread.
  - Removed by **Stabilize Hex** (see AP actions).

**Victory Conditions (per MVP spec §4 & §11):**
- Player controls the **Rebel HQ** (Rebel Encampment), and  
- No **Disorder** markers on any hex by Month 6, and  
- City of Mykonos remains controlled by the player, and  
- Before end of Month 6:
  - Control ≥ 4 hexes **and/or**
  - Rebel Influence = 0, and
  - Consequence Track < 5.

**Loss Conditions:**
- Stability reaches −4 (faction collapse), or
- Rebels control the City of Mykonos, or
- Consequence Track = 5, or
- Rebels control ≥ 3 hexes, or
- Month 6 ends without achieving Stability (as defined above) or while:
  - The Rebel army remains intact, or
  - Any hex still has Disorder.

The implementation must use these conditions exactly and avoid adding new victory/loss paths.

---

## Project Structure & Tech Expectations

**Language & Layout:**
- All code is **Python 3.x** and lives under `src/`.
- Scenario and rules data live under `data/` (e.g. `data/mykonos_v0.1.json`).
- Tests live under `tests/`.
- Design documentation, including the canonical MVP spec, lives in `docs/`.
- Agent prompts and role definitions live in `agent_prompts/`.

**Core Directories (High Level):**
- `src/` – Engine code for the Mykonos MVP (game loop, map representation, officers, tracks, events/rebels, etc.).
- `data/` – JSON/YAML configs encoding the scenario (map layout, tracks, officers, events, rebel script).
- `tests/` – Python test suites validating the behavior required by the MVP spec.
- `docs/` – Design documents, especially `docs/mykonos_mvp_spec_v1.md` (the contract).
- `analysis/forge-integrity-reports/` – Planner/architect reports about the Forge’s infrastructure (no deletions, only recommendations).

**Style & Practices:**
- Follow **PEP 8**.
- Use **type hints** for new functions and classes.
- Keep logic **modular and data‑driven**:
  - The engine consumes JSON data definitions instead of hard‑coding rules.
  - Major systems (map, officers, tracks, rebel script, events/rumors) should be separate modules with clear interfaces.
- Do **not** implement any mechanics explicitly listed as out of scope (e.g. combat, narrator AI, magic systems, class trees, expanded economies).

---

## In‑Scope vs Out‑of‑Scope (MVP)

**In Scope:**
- Monthly officer AP loop (3 officers, 30 AP each).
- 7‑hex province map and control rules.
- Rebel Influence and Consequence tracks.
- Event and Rumor system (as defined in the spec).
- Rebel unit and its monthly action script.

**Out of Scope (must NOT be implemented yet):**
- Any combat system or “ArenaSim”.
- Army recruitment, talents, magic, or class trees.
- Province‑wide economies beyond the defined tracks.
- Narrator AI and additional factions.

---

## Getting Started (High Level)

- **Read the rules:** Start with `.cursorrules` and `docs/mykonos_mvp_spec_v1.md`.  
- **Inspect data:** Review `data/mykonos_v0.1.json` to understand how the scenario is encoded.  
- **Explore engine code:** Walk through modules under `src/` to see how the game loop, map, officers, and tracks are wired together.  
- **Run tests:** From the project root, run your chosen test runner (e.g. `pytest` or `python -m unittest`) against the `tests/` directory once the environment is set up.

When expanding or refactoring the implementation, always ensure new work traces back to a requirement in `docs/mykonos_mvp_spec_v1.md` and remains within the MVP scope.


