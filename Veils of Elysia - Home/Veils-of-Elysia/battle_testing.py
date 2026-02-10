import battleSystem
import UnitTypes
import Leader

# initialize objects
leader1 = Leader.Leader(0, 0, 0, 0, 0, 0)
leader2 = Leader.Leader(0, 0, 0, 0, 0, 0)

test_count = 10000
retreat_threshold = 20

count = test_count
x_wins = 0
x_destroyed = 0
y_wins = 0
y_destroyed = 0
x_retreat = 0
y_retreat = 0
ties = 0
stand_still = 0

while count > 0:
    print(f"---------------------------------------------------------------------------------------------Count:", count)

    attacker = UnitTypes.UnitType('infantry')
    defender = UnitTypes.UnitType('infantry')

    print(f"Unit 1 has {attacker.health} health...")
    print(f"Unit 2 has {defender.health} health...")

    attacker.health, defender.health, attacker.morale, defender.morale = battleSystem.battle_round(
        attacker, defender, leader1, leader2, ' ', 5)

    if attacker.health > defender.health:
        x_wins += 1
    elif defender.health > attacker.health:
        y_wins += 1
    else:
        ties += 1

    if attacker.health > defender.health and defender.morale >= retreat_threshold:
        stand_still += 1
    if attacker.health < defender.health and attacker.morale >= retreat_threshold:
        stand_still += 1

    if attacker.morale <= retreat_threshold and attacker.health > 0:
        x_retreat += 1
    elif defender.morale <= retreat_threshold and defender.health > 0:
        y_retreat += 1

    if attacker.health == 0:
        x_destroyed += 1
    elif defender.health == 0:
        y_destroyed += 1

    count -= 1


print("- - - Total - - -")
print(f"------------------------------------------------")
print(f"| attacker won {int(x_wins/test_count * 100)}% of the time.\tX wins: {x_wins}\t Ties: {ties}")
print(f"| defender won {int(y_wins/test_count * 100)}% of the time.\tY wins: {y_wins}")
print(f"| attacker was destroyed {int(x_destroyed/test_count * 100)}% of the time. {x_destroyed} times destroyed.")
print(f"| defender was destroyed {int(y_destroyed/test_count * 100)}% of the time. {y_destroyed} times destroyed.")
print(f"| attacker retreated {int(x_retreat/test_count * 100)}% of the time. Attacker retreated {x_retreat} times.")
print(f"| defender retreated {int(y_retreat/test_count * 100)}% of the time. Defender retreated {y_retreat} times.")
print(f"| There are {stand_still} neutral interactions.")
print(f"| {int(stand_still/test_count * 100)}% of combat scenarios would continue to the next day.")