from character import Character

class PlayerCharacter(Character):
    def __init__(self, name: str, strength: int, dexterity: int, hit_points: int, armor_class: int):
        super().__init__(name, strength, dexterity, hit_points, armor_class)
        self.state["level"] = 1
        self.state["equipped_item"] = None

    @property
    def level(self) -> int:
        return self.state["level"]

    @property
    def equipped_item(self):
        return self.state["equipped_item"]

    def equip_item(self, index: int):
        if 0 <= index < len(self.inventory):
            self.state["equipped_item"] = self.inventory[index]

    def level_up(self):
        self.state["level"] += 1
        # Fully restore health and give a permanent +10 max HP boost for scaling higher levels
        self.state["hit_points"] = 45 + (self.state["level"] - 1) * 10 
        print(f"✨ Level Up! Your health has been fully restored to {self.state['hit_points']}!")

    def attack(self, target):
        import random
        print(f"⚔️ {self.name} swings at {target.name}!")
        
        dex_modifier = (self.state["dexterity"] - 10) // 2
        attack_roll = random.randint(1, 20) + dex_modifier
        
        if attack_roll >= target.armor_class:
            if self.equipped_item:
                # Pulls damage dynamically from shortsword random ranges
                damage_dealt = self.equipped_item.damage
                print(f"Using equipped weapon: {self.equipped_item.name}")
            else:
                damage_dealt = 1
                
            target.take_damage(damage_dealt)
            print(f"💥 HIT! {self.name} deals {damage_dealt} damage to {target.name}!")
        else:
            print(f"🛡️ MISS! The strike missed {target.name}.")
