## Forge Integrity Report – 2025‑11‑21

**Project:** Forge of WyrmSnack  
**Scenario Focus:** *The Uprising at Mykonos* (MVP)  
**Author Role:** Planner / Architect (INF) – following `.cursorrules` and `agent_prompts/planner.md`

---

## 1. Purpose of This Report

This is the first Forge Integrity Report for the Forge of WyrmSnack.  
Its purpose is to:

- **Assess** the current high‑level structure against the needs of the Mykonos MVP.  
- **Propose** a clear, minimal, and data‑driven architecture for the Forge that:
  - Fully supports the *Uprising at Mykonos* MVP.
  - Preserves the general integrity and future extensibility of the Forge.
- **Recommend** adjustments as additions or refactors only (no deletions), in line with Planner rules.

All recommendations below are scoped strictly to the MVP and do **not** introduce out‑of‑scope systems (combat, narrator AI, magic, etc.).

---

## 2. High‑Level Repository Structure (Current & Desired)

The existing top‑level layout already matches the governance rules in `.cursorrules`:

- `src/` – Python source code for the engine and scenario.
- `data/` – Scenario and rules data (e.g. `mykonos_v0.1.json`).
- `tests/` – Automated tests for all MVP features.
- `docs/` – Design and reference documentation, including the canonical spec.
- `agent_prompts/` – Role definitions and behavioral prompts for AI agents.
- `analysis/` – Integrity reports and design analysis.
- `forge-archives/` – Historical rule and game‑rules archives.
- `game-rules/`, `sims/`, `tools/` – Support for rules, simulations, and helper tooling.

**Recommendation 2.1 – Preserve this top‑level contract.**  
No deletions are advised; this layout is appropriate for multi‑scenario and long‑term Forge use.

---

## 3. Recommended Engine Module Architecture under `src/`

To keep the engine small, testable, and tightly aligned with the Mykonos MVP, the following module structure is recommended:

- **`src/core/`** – Scenario‑agnostic engine primitives.
  - `state.py` – Core `GameState` and value objects for global tracks (Supply, Consequence, Rebel Influence, Stability).
  - `time.py` – Month/turn management, enforcing the 6‑month cap and the 7‑step monthly loop.
  - `dice.py` – Generic dice/check utilities (e.g. d6 with modifiers), without combat mechanics.

- **`src/map/`**
  - `hex.py` – `Hex` entity (coordinates, tags, control state, disorder flags, HQ flags).
  - `province_map.py` – `ProvinceMap` for the 7‑hex Mykonos layout, including adjacency and queries by tag/type.

- **`src/factions/`**
  - `player_faction.py` – Mykonian Provincial Guard state (controlled hexes, supply, stability, faction ability).
  - `rebel_faction.py` – Rebel unit representation, control rules, and hooks for the rebel action script.

- **`src/officers/`**
  - `models.py` – Officer definitions (name, role, attributes, ability, flaw, AP).
  - `actions.py` – Implementation of the AP action list (`Secure Hex`, `Disperse Rebels`, `Recon Territory`, `Stabilize Hex`, `Gather Supply`, `Rally Militia`) in a data‑driven way.

- **`src/rebels/`**
  - `script.py` – Encodes the monthly rebel action script (Influence, Spread, Contest, Escalation) using data from JSON.

- **`src/events/`**
  - `deck.py` – Event deck and Rumor handling (draw, trigger, convert to rumor).
  - `models.py` – Event and Rumor data structures mapped from JSON.

- **`src/scenario/`**
  - `loader.py` – Reads `data/mykonos_v0.1.json` and instantiates `GameState`, `ProvinceMap`, officers, events, and rebel script.
  - `mykonos_loop.py` – High‑level monthly loop orchestrator that wires together core, map, officers, events, and rebels according to spec §2.

**Rationale:**  
This structure:
- Keeps each concern isolated (map vs officers vs rebels vs events).  
- Allows additional scenarios to reuse `core/`, `map/`, `events/`, etc.  
- Keeps the Mykonos scenario itself in `scenario/`, preserving Forge integrity as a multi‑scenario platform.

---

## 4. Recommended Data Model in `data/mykonos_v0.1.json`

Following the schema‑first guidance, the JSON for the Mykonos MVP should be able to fully encode:

- **Map layout**
  - List of hexes (id, coordinates, type/tag, HQ flags, starting controller).

- **Officers (3 total)**
  - Name, role, attributes, ability text, flaw text, and AP per month.

- **Tracks**
  - Initial values for Supply, Stability, Rebel Influence, Consequence, and configuration of min/max values.

- **Event cards and Rumors**
  - 6 card definitions (title, trigger condition, effects, influence/consequence deltas, rumor text, associated hex).

- **Rebel Unit Script**
  - Influence thresholds, spread/contest rules, escalation behavior, and priority ordering of hex types.

- **Victory / loss conditions**
  - Explicit configuration of win/loss conditions as logical rules attached to the state (e.g. “Rebels control ≥ 3 hexes”).

**Recommendation 4.1 – Centralize all tunable numbers in JSON.**  
AP costs, track thresholds, and Influence/Consequence deltas should be read from data files, not hard‑coded, to preserve the Forge’s tuning flexibility.

---

## 5. Testing and Quality Architecture in `tests/`

To uphold Forge integrity, tests should mirror the engine’s module boundaries:

- `tests/test_time_and_loop.py` – Month cap, 7‑step sequence, officer AP refresh.
- `tests/test_map_and_control.py` – Hex control, disorder, HQ behavior, and victory/loss by control.
- `tests/test_officer_actions.py` – AP spending, repeatable actions, attribute checks, and their effects on tracks/hexes.
- `tests/test_events_and_rumors.py` – Event triggers vs Rumor creation, rumor accumulation, and resolution effects.
- `tests/test_rebel_script.py` – Influence growth, spread/contest rules, escalation at Influence thresholds.
- `tests/test_victory_and_loss.py` – All explicit win/loss conditions from the spec, including Month 6 end states.

**Recommendation 5.1 – Treat tests as spec examples.**  
Each acceptance criterion in `docs/mykonos_mvp_spec_v1.md` should be demonstrably covered by at least one test.

---

## 6. Documentation and Agent Prompts

- `docs/mykonos_mvp_spec_v1.md` remains the **immutable design contract** for the MVP.
- `README.md` (root) provides a contributor‑friendly summary and entry point.
- `agent_prompts/` continues to define Planner, Developer, Tester, and Documentation agent behaviors so AI agents uphold Forge governance.

**Recommendation 6.1 – Keep docs and code synchronized.**  
Any deviation from the spec (temporary or experimental) should be explicitly documented in `docs/` and called out in tests, never silently implemented.

---

## 7. Non‑Destructive Change Policy

In accordance with Planner rules:

- **No file deletions** are recommended in this report.  
- Structural issues should be addressed by:
  - Adding new modules or packages.
  - Refactoring internal code while keeping public contracts stable where possible.
  - Recording deprecation/cleanup recommendations in future Forge Integrity Reports.

This policy preserves the historical and exploratory nature of the Forge while guiding it toward a clean, maintainable infrastructure for the Mykonos MVP and beyond.

---

## 8. Summary of Key Recommendations

- Preserve the existing top‑level directory layout (it already satisfies governance rules).  
- Organize `src/` into small, purpose‑built packages: `core/`, `map/`, `factions/`, `officers/`, `rebels/`, `events/`, `scenario/`.  
- Ensure `data/mykonos_v0.1.json` fully encodes map, officers, tracks, events/rumors, rebel script, and win/loss conditions.  
- Structure `tests/` to mirror engine modules and to directly encode the MVP spec’s acceptance criteria.  
- Keep documentation and implementation synchronized, and record all structural changes or deprecations through additional Forge Integrity Reports rather than deletions.


