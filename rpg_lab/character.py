class Character:
    def __init__(self, name: str, strength: int, dexterity: int, hit_points: int, armor_class: int):

        self.state = {
            "name": name,
            "strength": strength,
            "dexterity": dexterity,
            "hit_points": hit_points,
            "armor_class": armor_class,
            "inventory": []
        }

    @property
    def name(self) -> str:
        return self.state["name"]

    @property
    def hit_points(self) -> int:
        return self.state["hit_points"]

    @property
    def armor_class(self) -> int:
        return self.state["armor_class"]

    @property
    def inventory(self) -> list:
        return self.state["inventory"]

    def take_damage(self, amount: int):
        self.state["hit_points"] = max(0, self.state["hit_points"] - amount)

    def pickup_item(self, item):
        self.state["inventory"].append(item)

    def attack(self, target):
        import random
        print(f"⚔️ {self.name} attacks {target.name}!")
        
        # Roll a 20-sided die and add Dexterity modifier to see if it hits the target's Armor Class
        dex_modifier = (self.state["dexterity"] - 10) // 2
        attack_roll = random.randint(1, 20) + dex_modifier
        
        if attack_roll >= target.armor_class:
            # Calculate structural damage (base 1d4 strength mod for basic characters/NPCs)
            str_modifier = max(1, (self.state["strength"] - 10) // 2)
            damage_dealt = random.randint(1, 4) + str_modifier
            
            target.take_damage(damage_dealt)
            print(f"💥 HIT! {self.name} deals {damage_dealt} damage to {target.name}!")
        else:
            print(f"🛡️ MISS! {target.name} dodged the attack.")