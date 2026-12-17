import pyfiglet
from game import Game

def display_splash():
    # Generate the large ASCII title art
    ascii_title = pyfiglet.figlet_format("Wings of Fate")  # Replace "(whatever is in here)" with custom game title 
    print(ascii_title)
    
    # Standard text for the author details
    print("-" * 50)
    print("         Developed by: Jon Wales")
    print("-" * 50)
    print("\n")

if __name__ == "__main__":
    # Display the screen first thing upon starting
    display_splash()
    
    # Boot up and run the game engine loop
    game = Game()
    game.run()
