import json
import os
from player_character import PlayerCharacter
from weapons import Shortsword
from encounter import Encounter

class Game:
    def __init__(self):
        self.player_character = None
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.SAVE_FILE = os.path.join(base_dir, "save_data.json")

    def display_menu(self):
        print("\n=== GAME MENU ===")
        print("1. Start Random Encounter")
        print("2. Display Player Stats")
        print("3. Save Game")
        print("4. Load Game")
        print("5. Quit")

    def display_player_stats(self):
        if self.player_character:
            p = self.player_character
            print(f"\n--- {p.name} Stats ---")
            print(f"Level: {p.level}")
            print(f"HP: {p.hit_points}")
            print(f"AC: {p.armor_class}")
            
            # Show inventory contents
            inv_names = [item.name for item in p.inventory]
            print(f"Inventory: {', '.join(inv_names) if inv_names else 'Empty'}")
            
            # Show equipped status
            eq = p.equipped_item
            print(f"Equipped: {eq.name if eq else 'None'}")
        else:
            print("\n❌ No active character loaded.")

    def save(self):
        """Serializes and saves the character state to a JSON file."""
        if not self.player_character:
            print("\n❌ Nothing to save. Please create or load a character first.")
            return

        # Fetch the baseline dictionary state
        save_state = dict(self.player_character.state)

        save_state["inventory"] = [item.name for item in self.player_character.inventory]
        
        if self.player_character.equipped_item:
            save_state["equipped_item"] = self.player_character.equipped_item.name
        else:
            save_state["equipped_item"] = None

        try:
            with open(self.SAVE_FILE, "w") as f:
                json.dump(save_state, f, indent=4)
            print(f"\n💾 Game saved successfully to '{self.SAVE_FILE}'!")
        except Exception as e:
            print(f"\n❌ Error saving game file: {e}")

    def load(self):
        """Reads a JSON file and reconstructs the live PlayerCharacter object."""
        if not os.path.exists(self.SAVE_FILE):
            print(f"\n❌ No save file found at '{self.SAVE_FILE}'.")
            return

        try:
            with open(self.SAVE_FILE, "r") as f:
                raw_data = json.load(f)

            # 1. Reconstruct the fresh instance matching base characteristics
            loaded_player = PlayerCharacter(
                name=raw_data["name"],
                strength=raw_data["strength"],
                dexterity=raw_data["dexterity"],
                hit_points=raw_data["hit_points"],
                armor_class=raw_data["armor_class"]
            )

            # 2. Re-apply scalar state data fields
            loaded_player.state["level"] = raw_data.get("level", 1)

            # 3. Convert item text trackers back into instantiated Weapon classes
            for item_name in raw_data.get("inventory", []):
                if item_name == "Shortsword":
                    loaded_player.pickup_item(Shortsword())

            # 4. Handle matching weapon re-equipment
            eq_name = raw_data.get("equipped_item")
            if eq_name:
                for idx, item in enumerate(loaded_player.inventory):
                    if item.name == eq_name:
                        loaded_player.equip_item(idx)
                        break

            # Assign our fully built object directly to the running game engine
            self.player_character = loaded_player
            print(f"\n✨ Welcome back, {self.player_character.name}! Game loaded successfully.")

        except Exception as e:
            print(f"\n❌ Error loading file context: {e}")

    def run(self):
        print("\n--- RPG Initialization ---")
        choice = input("1) Start New Character\n2) Load Existing Character\nSelect choice: ")
        
        if choice == "2":
            self.load()
            # If load failed, force new character fallback so game loop doesn't break
            if not self.player_character:
                print("Defaulting to creating a new profile...")
                choice = "1"
                
        if choice == "1" or not self.player_character:
            name = input("\nEnter your hero's name: ")
            self.player_character = PlayerCharacter(name, 14, 12, 45, 12)
            # Give the player a starter weapon to test inventory systems
            self.player_character.pickup_item(Shortsword())
            self.player_character.equip_item(0)
            print(f"\n⚔️ Hero profile for {name} generated with a Shortsword!")

        while True:
            self.display_menu()
            option = input("Select an option: ")
            if option == "1":
                # Create an encounter matching the player's current progression level
                current_level = self.player_character.level
                battle = Encounter(current_level)
                
                # Start the battle engine loop
                battle.start(self.player_character)
            elif option == "2":
                self.display_player_stats()
            elif option == "3":
                self.save()
            elif option == "4":
                self.load()
            elif option == "5":
                print("\nClosing Wings of Fate. Goodbye!")
                break
            else:
                print("Invalid input selection.")
