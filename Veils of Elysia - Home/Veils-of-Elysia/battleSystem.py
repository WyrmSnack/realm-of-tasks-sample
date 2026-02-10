from UnitTypes import *
from Leader import Leader
import random

skill_weight = 3
ldr_morale_weight = 0.25
ldr_disc_weight = 0.3
combatSkill_weight = 4

def battle_round(xObject, yObject, xLeader, yLeader, terrain, round_num=5):
    # Terrain modifier
    if terrain == 'grassland':
        terrain_bonus_atk = 0.95
        terrain_bonus_def = 1.05
    else:
        terrain_bonus_atk = 1
        terrain_bonus_def = 1

    # starting conditions
    retreat = False
    retreat_threshold = 20
    round_count = round_num
    i = 1
    oUnit1 = xObject
    oUnit2 = yObject

    # fetch unit stats from the objects for iteration & updating
    unit1_health = int(oUnit1.health)
    unit2_health = int(oUnit2.health)

    unit1_morale = float(oUnit1.morale)
    unit2_morale = float(oUnit2.morale)



    # battle sim game loop
    # if both units have health and are not retreating, then the next round starts
    while unit1_health > 0 and unit2_health > 0 and retreat == False and round_count > 0:
        unit1_attacking = False
        unit2_attacking = False
        print(f"\n------ Round {i} ------")
        i += 1
        print(" - - - - - - - - - - ")

        # unit accuracy check phase
        unit1_acc = oUnit1.accuracy
        unit2_acc = oUnit2.accuracy

        unit1_accuracy = random.randint(1, int(unit1_acc))
        unit2_accuracy = random.randint(1, int(unit2_acc))
        while unit1_accuracy == unit2_accuracy:
            # If the armies have matching acc rolls, then re-roll
            unit1_accuracy = random.randint(1, int(unit1_acc))
            unit2_accuracy = random.randint(1, int(unit2_acc))

        print(f"Unit 1 accuracy: {unit1_accuracy}")
        print(f"Unit 2 accuracy: {unit2_accuracy}")

        if unit1_accuracy > unit2_accuracy:
            # If the first army has a higher acc roll, retrieve unit stats
            unit1_attacking = True
            unit2_attacking = False

            terrain_mod = terrain_bonus_atk
            terrain_mod_def = terrain_bonus_def

            atk = int(oUnit1.ATK)
            disc = float(oUnit1.discipline)
            combatSkill = int(xLeader.combatSkill)
            morale = unit1_morale
            accuracy = unit1_acc

            defense = int(oUnit2.DEF)
            disc_def = float(oUnit2.discipline)
            morale_def = unit2_morale

            morale_bonus = int(xLeader.leaderMorale)
            discipline_bonus = int(xLeader.leaderDiscipline)
            if oUnit1.unit_type == 'infantry':
                atk_bonus = int(xLeader.iSkill)
            elif oUnit1.unit_type == 'cavalry':
                atk_bonus = int(xLeader.cSkill)
            else:
                atk_bonus = int(xLeader.aSkill)

            def_bonus = int(yLeader.iSkill)
            morale_bonus_def = int(yLeader.leaderMorale)
            discipline_bonus_def = int(yLeader.leaderDiscipline)

            round_count -= 1

        else:
            # If the second army has a higher acc roll, retrieve unit stats
            unit1_attacking = False
            unit2_attacking = True

            terrain_mod = terrain_bonus_def
            terrain_mod_def = terrain_bonus_atk

            atk = int(oUnit2.ATK)
            disc = float(oUnit2.discipline)
            combatSkill = int(yLeader.combatSkill)
            morale = unit2_morale
            accuracy = unit2_acc

            defense = int(oUnit1.DEF)
            disc_def = float(oUnit1.discipline)
            morale_def = unit1_morale

            morale_bonus = int(yLeader.leaderMorale)
            discipline_bonus = int(yLeader.leaderDiscipline)
            if oUnit2.unit_type == 'infantry':
                atk_bonus = int(yLeader.iSkill)
            elif oUnit2.unit_type == 'cavalry':
                atk_bonus = int(yLeader.cSkill)
            else:
                atk_bonus = int(yLeader.aSkill)


            if oUnit2.unit_type == 'infantry':
                def_bonus = int(xLeader.iSkill)
            elif oUnit2.unit_type == 'cavalry':
                def_bonus = int(xLeader.cSkill)
            else:
                def_bonus = int(xLeader.aSkill)

            morale_bonus_def = int(xLeader.leaderMorale)
            discipline_bonus_def = int(xLeader.leaderDiscipline)

            round_count -= 1

        # Attack efficiency calculation
        eff = int((atk + (atk_bonus * skill_weight) + (combatSkill * combatSkill_weight)) *
                  10 * (morale / 100 + (morale_bonus * ldr_morale_weight)) *
                  (disc + (discipline_bonus * ldr_disc_weight)) * terrain_mod * random.randint(1, 6))

        # Casualty calculation phase
        casualties = int(eff - (defense + (def_bonus * skill_weight)) *
                         10 * (disc_def + discipline_bonus_def * ldr_disc_weight) *
                         ((morale_def / 100) + morale_bonus_def * ldr_morale_weight) * terrain_mod_def)

        if casualties < 0:
            casualties = 0
        print(f" > Attack efficiency: {eff}")
        print(f" > Casualties: {casualties} soldiers lost....\n")

        # Display results of the Casualty phase and details for the end of the round.
        if unit1_attacking:
            unit2_health = oUnit2.update_unit_health(unit2_health, casualties)
            unit2_morale = oUnit2.update_unit_morale_DEF(unit2_health, unit2_morale, casualties)
            unit1_morale = oUnit1.update_unit_morale_ATK(unit1_health, unit1_morale, casualties)

            print(f"------------------------ Attackers: Unit 1 Health --> {unit1_health}")
            print(f"------------------------------------Unit 1 Morale --> {unit1_morale}")
            print(f"-------------------------- Defense: Unit 2 Health --> {unit2_health}")
            print(f"------------------------------------Unit 2 Morale --> {unit2_morale}")
            if unit2_morale <= retreat_threshold:
                print(f"Unit 2 retreats...\n")
                retreat = True

        if unit2_attacking:
            unit1_health = oUnit1.update_unit_health(unit1_health, casualties)
            unit1_morale = oUnit1.update_unit_morale_DEF(unit1_health, unit1_morale, casualties)
            unit2_morale = oUnit2.update_unit_morale_ATK(unit2_health, unit2_morale, casualties)
            print(f"------------------------ Attackers: Unit 1 Health --> {unit1_health}")
            print(f"------------------------------------Unit 1 Morale --> {unit1_morale}")
            print(f"-------------------------- Defense: Unit 2 Health --> {unit2_health}")
            print(f"------------------------------------Unit 2 Morale --> {unit2_morale}\n")
            if unit1_morale <= retreat_threshold:
                print(f"Unit 1 retreats...\n")
                retreat = True

    oUnit1.health, oUnit1.morale = unit1_health, unit1_morale
    oUnit2.health, oUnit2.morale = unit2_health, unit2_morale

    return oUnit1.health, oUnit2.health, oUnit1.morale, oUnit2.morale

