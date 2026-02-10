Back to [[Veils of Elysia Table of Contents]]

The combat system of "Europa Universalis IV" (EU4) offers a comprehensive model for simulating land warfare in a strategy game, with several critical factors that could be adapted for your mathematical model:

1. **Unit Placement and Combat Phases**: Combat involves units placed in two rows, with infantry typically in the front and artillery in the back, and cavalry on the flanks. The system manages unit engagement, flanking, reinforcements, and morale-based retreats.

2. **Terrain Modifiers**: The terrain of a province affects combat, imposing penalties or bonuses to movement speed and defender advantages. For example, mountains give a significant defensive bonus, while farmlands offer the least. This would be a crucial factor in your model【14†source】.

3. **Crossing Penalties**: Armies attacking across rivers or straits, or conducting amphibious landings, incur penalties to their dice rolls, impacting combat outcomes. A higher maneuver rating of a commander can negate these penalties【15†source】.

4. **Siege Dynamics**: The roles of attacker and defender can reverse in a siege situation, with specific penalties applying. Winning a siege battle can provide immediate bonuses to the siege progress【16†source】.

5. **Combat Width**: This determines how many units can engage at once, with the potential for larger armies to flank smaller ones. Combat width increases with military technology level, allowing for more troops to be used effectively【17†source】.

Resource: [EU4 Rules](https://eu4.paradoxwikis.com/Land_warfare)
For a mathematical model, you’d want to create formulas that take these factors into account, allowing for the calculation of battle outcomes based on unit composition, terrain, leadership, and army size. Integrating these aspects into round-based calculations would provide a dynamic and realistic simulation of combat.