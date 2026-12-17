from character import Character

class NPC(Character):
    def __init__(self, name: str, strength: int, dexterity: int, hit_points: int, armor_class: int):
        super().__init__(name, strength, dexterity, hit_points, armor_class)

class Goblin(NPC):
    def __init__(self, name: str):
        super().__init__(name, strength=8, dexterity=14, hit_points=12, armor_class=11)