# The Uprising at Mykonos — MVP Spec v1.0

**Status:** Draft
**Owner:** Kevin Wilkins
**Purpose:** Canonical ruleset for the MVP. All code MUST comply.

---

## 1. Core Fantasy of the MVP

"Three officers are tasked by House Darynth to suppress a peasant's uprising on the outskirts of Mykonos. The three officers struggle to contain the spreading peasant uprising, making monthly decisions that either stabilize the region or plunge it into chaos."

---

## 2. Time Scale & Turn Sequence (The MVP Loop)

- This is the sole system the MVP must prove
- The game is played in Months.
- Each Month: 7-step loop:
  1. Each officer receives 30 AP (action points)
  2. The player assigns each Officer Actions (AP -> Actions)
  3. Chronicler begins pulling Event cards as needed, then resolves actions in map order
  4. Untriggered Events generate Rumors on the battlefield (Rumors are pieces of information that clue players to something occurring in a specific hex tile or location in a city)
  5. Rebel Unit acts
  6. Check for Collapse of Stability (d6 roll with a bonus added from current state of province)
  7. Advance to next Month

Month Cap: **6 Months maximum**.

---

## 3. The Map Layout - The Province of Mykonos

- A simplified micro-province representing Mykonos
- The province of Mykonos has **7 total hexes** for this MVP.
- This gameplay takes place on a 30 x 20 (29, 19)hexgrid organized in a “odd-q” vertical layout that shoves odd columns down.

List each hex with tags:

- Coord: (21, 8) City of Mykonos — Player HQ, starting controlled.
- Coord: (17, 7) Rebel Encampment — Rebel HQ, initially rebel-controlled.
- Coord: (20, 9) Coastal Farmland — starting controlled.
- Coord: (19, 8) Hills — starting controlled.
- Coord: (19, 7) Outer Village — starting controlled.
- Coord: (18, 8) Forest — starting controlled.
- Coord: (20, 8) Abandoned Quarry — starting controlled.

Hex Rules:

- A hex is controlled by the player unless the Rebel army executes the 'pillage' action while present on that hex. The hex gains the 'disorder' effect until the player army uses the 'restore order' action on that hex enough to equal a value of 10, to restore ownership back to the player.
- HQ hexes have special protection: The city is claimed by the first army to occupy that hex and perform the 'restore order' action to enough to equal a value of 30. The player is defeated if the Rebel army occupies the city. Victory is immediately achieved if the player's army occupies the Rebel Encampment.

---

## 4. Player Faction – Mykonian Provincial Guard

**Starting State:**

- Controlled Hexes: (21, 8) City of Mykonos, (17, 7) Coastal Farmland, (19, 8) Hills, (19, 7) Outer Village, (18, 8) Forest, (20, 8) Abandoned Quarry.
- Supply: 0.
- Stability: 2.
- Faction Ability: **Rally the Guard** — once per game, reroll any failed check.

**Victory Conditions:**

- Player controls the Rebel HQ.
- No Disorder markers on any hex by Month 6.
- City of Mykonos remains controlled by player.

**Loss Conditions:**

- Stability reaches -4, resulting in Faction collapse (defeat).
- Rebels control the City of Mykonos.
- Month 6 ends with the Rebel army in tact or with Disorder present on any hex on the map.

---

UNREVISED BELOW:

## 5. Officers (3 Total)

Each Officer has:

- Name
- Role (Commander / Inspector / Quartermaster)
- 2 Attributes (Command, Cunning, Resolve, Lore)
- 1 Ability (one sentence)
- 1 Flaw (triggers on natural 1–2)
- 30 AP per Month
- Can repeat Actions if AP allows

List Officers:

### Officer 1 – Warlord

- Attributes:
  - Leadership: ; Combat: ; Tactics: ; Governance: ; Diplomacy: ; Agility: ; Endurance: ; Wisdom: ; Culture: ; Economy: ; Exploration: .
- Ability:
- Flaw:

### Officer 2 – Strategist

- Attributes:
  - Leadership: ; Combat: ; Tactics: ; Governance: ; Diplomacy: ; Agility: ; Endurance: ; Wisdom: ; Culture: ; Economy: ; Exploration: .
- Ability:
- Flaw:

### Officer 3 – Enchanter

- Attributes:
  - Leadership: ; Combat: ; Tactics: ; Governance: ; Diplomacy: ; Agility: ; Endurance: ; Wisdom: ; Culture: ; Economy: ; Exploration: .
- Ability:
- Flaw:

---

## 6. Attribute system

**Attributes and Skills:** Characters have core attributes (Leadership, Combat, Wisdom, Agility, Endurance, Tactics, Governance, Diplomacy, Economy, Culture, Exploration) rated on a scale (for example 1–6). Each attribute governs related skills; for instance, Intelligence influences arcane lore and tactics, while Charisma governs diplomacy and leadership. Players choose skills (e.g. Riding, Command, Espionage, Theology) ranked by points or levels, reflecting training and talent.


---

## 7. AP Economy & Officer Actions

### AP Rules

- Each Officer begins each Month with **30 AP**.
- AP does NOT carry over.
- An Officer may take any Action any number of times if AP allows.

### Action List (Exact)

1. **Secure Hex** – 10 AP

   - Check: Command
   - Success / Mixed / Failure: [DEFINE]
2. **Disperse Rebels** – 10 AP

   - Check: Command
   - Effects: [DEFINE]
3. **Recon Territory** – 5 AP

   - Check: Cunning
   - Effects: [DEFINE]
4. **Stabilize Hex** – 10 AP

   - Check: Resolve
   - Effects: [DEFINE]
5. **Gather Supply** – 10 AP

   - Check: Lore
   - Effects: [DEFINE]
6. **Rally Militia** – 20 AP

   - Check: Command
   - Effects: [DEFINE]

---

## 8. Global Tracks & Tokens

### Supply

- Starts at 2.
- Gained by:
- Spent on:

### Consequence Track (0–5)

- Increased by failure states.
- At 5 → **Collapse (loss)**.

### Rebel Influence Track (0–5)

- Increased by Events / Rebel Actions.
- At 5 → **Province falls (loss)**.

### Disorder Markers

- Added by triggered Events / Rebel spread.
- Removed by **Stabilize Hex**.

---

## 9. Rebel Uprising Model

### Rebel Unit

- Single abstract unit representing the uprising.
- Starts in Rebel Encampment hex.

### Rebel Control

- Rebels control any hex they successfully contest.

### Rebel Influence Track

- 0–5 scale; effects at thresholds: [DEFINE]

---

## 10. Rebel Action Script (Each Month)

1. **Influence Step:**

   - If Influence < threshold, increase based on [conditions].
2. **Spread Step:**

   - If adjacent neutral hex exists → attempt Spread.
3. **Contest Step:**

   - If adjacent to player-controlled hex → attempt to Contest.
4. **Escalation Step:**

   - At Influence 3 → [DEFINE].
   - At Influence 5 → **Immediate Loss**.

### Rebel Priorities

Rank hex types in order:
`Outer Village > Farmland > Hills District > Forest Track > Quarry`

---

## 11. Event & Rumor System

### Event Deck

- Total: **6 cards**
- Shuffle at start.

### Monthly Event Draw

- If Trigger met → resolve Event.
- If not met → becomes **Rumor**.

### Rumors

- A Rumor is a 1-sentence hint tied to a named hex.
- Rumors accumulate until players investigate or hexes change state.

### Event Structure Template

- Title
- Trigger
- Effect on Trigger
- Influence/Consequence changes
- Rumor hint (if untriggered)

---

## 12. Victory & Loss Conditions (Exact)

### Victory – Stability Achieved

- Control ≥ 4 hexes **and/or**
- Rebel Influence = 0 **and**
- Consequence Track < 5
- Achieved before end of Month 6.

### Loss – Collapse

- Consequence Track = 5
- OR Rebels control ≥ 3 hexes
- OR Month 6 ends without Stability

---

## 13. Out of Scope (Explicit)

The following are **NOT** part of the MVP and MUST NOT appear in rules or code:

- Combat system of any kind
- Army units, formation rules, morale, damage
- Narrator AI
- Class/talent trees
- Magic systems
- Province economies beyond defined Tracks
- Additional factions

END OF SPEC
