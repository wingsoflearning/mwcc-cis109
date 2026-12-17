class Item:
    def __init__(self, name: str, min_damage: int, max_damage: int): #damage_modifier: int = 0):
        self.name = name
        self._min_damage = min_damage
        self._max_damage = max_damage
        #setup for later weapons to add a structural modifier to damage (like a longsword or greatsword)
        #self._damage_modifier = damage_modifier

    @property
    def damage(self) -> int:
        import random
        # Base damage calculation from min to max plus any structural modifiers
        base_dmg = random.randint(self._min_damage, self._max_damage)
        return base_dmg #+ self._damage_modifier
