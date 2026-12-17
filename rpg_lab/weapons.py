from item import Item

class Shortsword(Item):
    def __init__(self):
        # Setting default values
        super().__init__(name="Shortsword", min_damage=1, max_damage=6) #damage_modifier=0)

#add a longsword and other weapons later
# class Longsword(Item):
#     def __init__(self):
#         # Setting default values
#         super().__init__(name="Longsword", min_damage=1, max_damage=8, damage_modifier=0.5)
