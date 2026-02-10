
---

## Combat System Process (per round)

### 1) Reinforcement Phase

At the beginning of each day (perform every 5 rounds at the start of the day's set of 5 rounds), reinforcements equal to the faction’s **reinforcement‑rate** (modified by attrition) replace casualties removed in previous rounds.

### 2) Accuracy Roll – who gains the upper hand?

Both armies roll 1d6.  
_The higher roll is the “upper‑hand” army for this round._  
Only the upper‑hand army proceeds to calculate **Eff_i,c,a** (Attack Efficiency).

### 3) Attack Efficiency (Eff_i,c,a)

Eff_i,c,a ​= ( Atk_i,c,a ​)( M + Lm​ )( D + Ld ​)( 1d6 + Lt ​) T

_At the end of the round the losing army **does not** calculate an efficiency value._

### 4) Damage Calculation – casualties on the defending army

C = Eff_i,c,a ​ − ( DEF_i,c,a​ + Lt,DEF ​)( D,DEF​ + Ld,DEF ​)( M,DEF​ + Lm,DEF​ ) T,DEF


- After C is found, the **attacking army** suffers blow‑back damage equal to **0 % – 60 %** of C, determined by a **qd6** roll (0 = 0 %, 6 = 60 %).
    

### 5) Morale Adjustment

Δ(M,
*DEF​) = − C / N,DEF​  

​Δ(M,ATK​) = C / N,ATK​​

---

### Variable & Subscript Key

|Symbol|Meaning|Notes|
|---|---|---|
|**Atk_i,c,a**|Attack strength of any unit type (infantry _i_, cavalry _c_, artillery _a_)|‑|
|**DEF_i,c,a**|Defense strength (same sub‑type convention)|Pulled from defending army’s stat block|
|**M**|Morale|“DEF” suffix = defender’s value|
|**D**|Discipline|“DEF” suffix = defender’s value|
|**L_m, L_d, L_t**|Leadership bonuses to Morale, Discipline, Tactics|Separate _DEF_ versions apply to the defender|
|**T**|Terrain modifier (attacker)|**T_DEF** is the defender’s terrain modifier|
|**N**|Original unit/army size|Subscripted as _DEF_ or _ATK_|
|**C**|Casualties inflicted on defender this round|Positive number; may be zero or negative (negative means no losses)|
|**qd6**|A qualitative d6 whose result maps 0 – 5 – … – 60 % for blow‑back|Custom table you defined|

_Subscript pattern:_

- **_DEF**  → value belongs to the army currently on **defense**
    
- **_i**, **_c**, **_a** → value specific to _infantry_, _cavalry_, or _artillery_
    
- Combined form **_i,c,a** signifies “any applicable unit type.”
    

---

Everything above reflects your exact corrections (no PDEF, Ĉ, or T̃; (1d6 + L_t) used; reinforcement moved to the start). Let me know if any further tweaks are needed!