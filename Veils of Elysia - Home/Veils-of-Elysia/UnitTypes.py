class UnitType:
    def __init__(self, unit_type):
        if unit_type == 'infantry':
            self.unit_type = 'infantry'
            self.health = 1000
            self.ATK = 10
            self.DEF = 10
            self.morale = 100
            self.discipline = 1.0
            self.accuracy = 6

        if unit_type == 'cavalry':
            self.unit_type = 'cavalry'
            self.health = 1000
            self.ATK = 12
            self.DEF = 6
            self.morale = 110
            self.discipline = 1.05
            self.accuracy = 5

        if unit_type == 'artillery':
            self.unit_type = 'artillery'
            self.health = 1000
            self.ATK = 16
            self.DEF = 4
            self.morale = 90
            self.discipline = 0.85
            self.accuracy = 4



    def update_unit_health(self, unit_health, damage):
        if unit_health > 0:
            unit_health -= int(damage)
            if unit_health < 0:
                unit_health = 0
        return unit_health

    def update_unit_morale_ATK(self, unit_health, unit_morale, damage):
        if unit_health <= 0:
            unit_health = 0.1
        if unit_morale > 0:
            unit_morale += unit_morale * (damage / unit_health) * self.discipline
            if unit_morale > 110:
                unit_morale = 110
        else:
            unit_morale = 0
        return int(unit_morale)

    def update_unit_morale_DEF(self, unit_health, unit_morale, damage):
        if unit_health <= 0:
            unit_health = 0.1
        if unit_morale > 0:
            unit_morale -= unit_morale * (damage / unit_health) * (0.75/self.discipline)
            if unit_morale < 0:
                unit_morale = 0
        else:
            unit_morale = 0
        return unit_morale