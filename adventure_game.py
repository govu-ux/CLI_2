#!/usr/bin/env python3
import sys
import os

class AdventureGame:
    def __init__(self):
        self.current_scene = "start"
        self.game_over = False
        self.scenes = {
            "start": {
                "description": """
================================================================
                    THE CRYSTAL CAVE QUEST                   
================================================================

You are Maya, a brave explorer seeking the legendary Crystal of Eternal Light
hidden deep within the Whispering Caves. The crystal is said to grant one wish
to whoever finds it, but many have entered these caves and never returned.

You stand at the cave entrance. Two tunnels stretch before you into darkness.
The left tunnel echoes with the sound of dripping water.
The right tunnel has a faint, warm breeze flowing from it.

Your torch flickers in the cave's entrance...""",
                "left": "water_tunnel",
                "right": "warm_tunnel"
            },
            
            "water_tunnel": {
                "description": """
You follow the sound of dripping water down a narrow, slippery passage.
The walls glisten with moisture, and strange phosphorescent moss provides
an eerie blue glow. You hear the sound of rushing water ahead.

You reach an underground river with two crossing points:
- Left: A rickety wooden bridge swaying over the rapids
- Right: Stepping stones partially submerged in calmer water""",
                "left": "bridge",
                "right": "stones"
            },
            
            "warm_tunnel": {
                "description": """
The warm breeze leads you through a wider tunnel lined with smooth stone.
Ancient symbols are carved into the walls, glowing faintly with inner light.
The air grows warmer as you progress deeper.

You enter a vast chamber with two passages:
- Left: A narrow crack in the wall with cool air flowing through
- Right: A grand archway with warm, golden light beyond""",
                "left": "crack",
                "right": "archway"
            },
            
            "bridge": {
                "description": """
You carefully cross the swaying bridge. Halfway across, a plank breaks!
You grab the rope and swing to safety, but your torch falls into the water.
In the darkness, you feel along the wall and find two paths:

- Left: A smooth tunnel that slopes upward
- Right: A rough passage that descends deeper""",
                "left": "smooth_up",
                "right": "rough_down"
            },
            
            "stones": {
                "description": """
You hop across the stepping stones successfully. The water is crystal clear,
and you notice something glinting at the bottom - ancient coins!
You're now in a circular chamber with murals depicting the crystal's history.

Two doorways lead onward:
- Left: Through a curtain of hanging vines
- Right: Up a spiral staircase carved from stone""",
                "left": "vines",
                "right": "spiral"
            },
            
            "crack": {
                "description": """
You squeeze through the narrow crack and emerge in a small chamber filled
with glowing crystals - but none are the one you seek. However, the crystals
illuminate two hidden passages:

- Left: A tunnel that seems to lead back toward the surface
- Right: A passage that descends toward a distant, pulsing light""",
                "left": "surface",
                "right": "pulsing_light"
            },
            
            "archway": {
                "description": """
You walk through the golden archway into a magnificent hall with towering
columns. Ancient guardians' statues line the walls, their eyes seeming to
follow your movement. At the far end, two massive doors await:

- Left: A door marked with moon symbols, cool to the touch
- Right: A door marked with sun symbols, warm and inviting""",
                "left": "moon_door",
                "right": "sun_door"
            },
            
            "smooth_up": {
                "description": """
The smooth tunnel leads you upward to a chamber filled with mirrors.
In the center sits a pedestal with the Crystal of Eternal Light!
But as you approach, you realize some mirrors show your reflection,
while others show different versions of yourself.

- Left: Touch the mirror showing you as a wise sage
- Right: Touch the mirror showing you as a brave warrior""",
                "left": "victory_sage",
                "right": "victory_warrior"
            },
            
            "rough_down": {
                "description": """
The rough passage leads to a dead end filled with the bones of previous
explorers. A warning is scratched into the wall: 'Turn back, the crystal
chooses its keeper.' You have no choice but to retreat.

GAME OVER - You must find another path to the crystal.""",
                "left": None,
                "right": None,
                "ending": "defeat"
            },
            
            "vines": {
                "description": """
You push through the hanging vines and discover they're actually the roots
of an ancient tree growing above. The tree speaks: 'I am the Guardian.
Answer correctly: What do you seek?'

- Left: Say 'The Crystal of Eternal Light'
- Right: Say 'Power and riches'""",
                "left": "correct_answer",
                "right": "wrong_answer"
            },
            
            "spiral": {
                "description": """
The spiral staircase leads up to a chamber where the Crystal of Eternal Light
floats in mid-air, surrounded by swirling energy. But a voice echoes:
'Prove your worth - what is your true intention?'

- Left: 'To help others with my wish'
- Right: 'To become the most powerful person alive'""",
                "left": "victory_helper",
                "right": "crystal_rejects"
            },
            
            "surface": {
                "description": """
You follow the tunnel back toward the surface, but it leads to a different
exit entirely. You emerge on a mountainside, far from where you started.
The crystal remains hidden in the depths below.

GAME OVER - You escaped, but without the crystal.""",
                "left": None,
                "right": None,
                "ending": "escape"
            },
            
            "pulsing_light": {
                "description": """
You follow the pulsing light deeper underground and discover it's coming
from the Crystal of Eternal Light itself! It rests in a simple alcove,
unguarded. As you approach, it pulses brighter.

- Left: Approach slowly and respectfully
- Right: Grab the crystal quickly""",
                "left": "victory_respectful",
                "right": "crystal_trap"
            },
            
            "moon_door": {
                "description": """
Behind the moon door lies a chamber of eternal night, filled with shadow
creatures that whisper secrets of the cave. They offer to guide you to
the crystal, but demand a price.

- Left: Accept their guidance and pay the price
- Right: Decline and try to find your own way""",
                "left": "shadow_guide",
                "right": "lost_in_dark"
            },
            
            "sun_door": {
                "description": """
The sun door opens to a chamber blazing with golden light. In the center,
the Crystal of Eternal Light hovers above a pedestal, but the light is
so bright it's painful to look at directly.

- Left: Shield your eyes and approach carefully
- Right: Look directly at the crystal with determination""",
                "left": "victory_careful",
                "right": "blinded"
            },
            
            # Victory endings
            "victory_sage": {
                "description": """
================================================================
                         VICTORY!                             
================================================================

You touch the sage mirror and feel ancient wisdom flow through you.
The Crystal of Eternal Light appears in your hands, glowing softly.
You have gained not just the crystal, but the wisdom to use it well.

Your wish: To bring knowledge and healing to the world.
The crystal grants your wish, and you become a legendary healer.

Congratulations, Maya the Wise!""",
                "left": None,
                "right": None,
                "ending": "victory"
            },
            
            "victory_warrior": {
                "description": """
================================================================
                         VICTORY!                             
================================================================

You touch the warrior mirror and feel courage surge through you.
The Crystal of Eternal Light materializes in your grasp, pulsing with power.
You have proven yourself worthy through bravery and determination.

Your wish: To protect the innocent from all dangers.
The crystal grants your wish, and you become a legendary guardian.

Congratulations, Maya the Brave!""",
                "left": None,
                "right": None,
                "ending": "victory"
            },
            
            "victory_helper": {
                "description": """
================================================================
                         VICTORY!                             
================================================================

The crystal descends into your hands, warm and welcoming.
Your selfless intention has proven you worthy.
The Crystal of Eternal Light chooses those with pure hearts.

Your wish: To end suffering and bring joy to all.
The crystal grants your wish, and the world becomes a better place.

Congratulations, Maya the Compassionate!""",
                "left": None,
                "right": None,
                "ending": "victory"
            },
            
            "victory_respectful": {
                "description": """
================================================================
                         VICTORY!                             
================================================================

Your respectful approach pleases the crystal's guardian spirit.
The Crystal of Eternal Light floats gently into your hands,
acknowledging your reverence for its power.

Your wish: To use this gift responsibly and humbly.
The crystal grants your wish, and you become a wise leader.

Congratulations, Maya the Respectful!""",
                "left": None,
                "right": None,
                "ending": "victory"
            },
            
            "victory_careful": {
                "description": """
================================================================
                         VICTORY!                             
================================================================

Your careful approach allows you to reach the crystal safely.
The Crystal of Eternal Light dims to a comfortable glow as you near,
recognizing your wisdom and patience.

Your wish: To bring light to dark places in the world.
The crystal grants your wish, and you become a beacon of hope.

Congratulations, Maya the Wise!""",
                "left": None,
                "right": None,
                "ending": "victory"
            },
            
            "correct_answer": {
                "description": """
The Guardian Tree nods approvingly. 'You seek with pure intent.'
The vines part to reveal the Crystal of Eternal Light growing
from the tree's roots like a luminous fruit.

================================================================
                         VICTORY!                             
================================================================

The crystal detaches and floats into your hands.
Your honest answer has proven your worthiness.

Congratulations, Maya the Truthful!""",
                "left": None,
                "right": None,
                "ending": "victory"
            },
            
            # Defeat endings
            "wrong_answer": {
                "description": """
The Guardian Tree's voice turns cold. 'Greed has no place here.'
The vines grow thick and impenetrable, blocking all paths.
You are trapped forever in the chamber.

GAME OVER - The crystal rejects those with selfish hearts.""",
                "left": None,
                "right": None,
                "ending": "defeat"
            },
            
            "crystal_rejects": {
                "description": """
The crystal's energy turns dark and repels you violently.
You're thrown back down the stairs, and the chamber seals itself.
The crystal will never accept someone who seeks power for its own sake.

GAME OVER - Your selfish desire has cost you everything.""",
                "left": None,
                "right": None,
                "ending": "defeat"
            },
            
            "crystal_trap": {
                "description": """
As you grab the crystal hastily, it burns your hands and disappears!
A voice echoes: 'Patience and respect are required.'
The chamber begins to collapse around you.

GAME OVER - Your impatience has triggered the crystal's defenses.""",
                "left": None,
                "right": None,
                "ending": "defeat"
            },
            
            "shadow_guide": {
                "description": """
The shadow creatures lead you through twisting passages to the crystal,
but the price they demanded was your memories of the surface world.
You find the crystal but can never return home.

GAME OVER - Victory with a terrible cost.""",
                "left": None,
                "right": None,
                "ending": "pyrrhic"
            },
            
            "lost_in_dark": {
                "description": """
Without the shadows' guidance, you wander the dark passages endlessly.
Your torch eventually burns out, and you become lost forever
in the maze-like chambers beneath the earth.

GAME OVER - Pride led to your downfall.""",
                "left": None,
                "right": None,
                "ending": "defeat"
            },
            
            "blinded": {
                "description": """
The crystal's intense light blinds you permanently.
Though you can feel its presence, you can never see to claim it.
You stumble through the caves, forever seeking what you cannot grasp.

GAME OVER - Sometimes caution is wiser than determination.""",
                "left": None,
                "right": None,
                "ending": "defeat"
            }
        }

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def display_scene(self):
        self.clear_screen()
        scene = self.scenes[self.current_scene]
        print(scene["description"])
        
        if "ending" in scene:
            self.game_over = True
            return
            
        print("\n" + "="*60)
        print("Choose your path: (left/l) or (right/r)")
        print("Commands: help, quit")
        print("="*60)

    def get_user_input(self):
        while True:
            choice = input("\n> ").strip().lower()
            
            if choice in ['quit', 'q', 'exit']:
                print("\nThanks for playing The Crystal Cave Quest!")
                sys.exit(0)
            elif choice in ['help', 'h']:
                self.show_help()
                continue
            elif choice in ['left', 'l']:
                return 'left'
            elif choice in ['right', 'r']:
                return 'right'
            else:
                print("Invalid command! Use 'left'/'l', 'right'/'r', 'help', or 'quit'")

    def show_help(self):
        print("""
================================================================
                            HELP                              
================================================================

Commands:
  left, l     - Choose the left path
  right, r    - Choose the right path  
  help, h     - Show this help message
  quit, q     - Exit the game

Goal: Navigate through the Whispering Caves to find the Crystal of 
      Eternal Light. Make wise choices - some paths lead to victory,
      others to defeat. Your decisions matter!

Press Enter to continue...""")
        input()

    def process_choice(self, choice):
        scene = self.scenes[self.current_scene]
        next_scene = scene.get(choice)
        
        if next_scene and next_scene in self.scenes:
            self.current_scene = next_scene
        else:
            print("That path is blocked! Choose another direction.")
            input("Press Enter to continue...")

    def play_again(self):
        while True:
            choice = input("\nWould you like to play again? (y/n): ").strip().lower()
            if choice in ['y', 'yes']:
                return True
            elif choice in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' for yes or 'n' for no.")

    def run(self):
        while True:
            self.current_scene = "start"
            self.game_over = False
            
            while not self.game_over:
                self.display_scene()
                if not self.game_over:
                    choice = self.get_user_input()
                    self.process_choice(choice)
            
            # Game ended, ask if they want to play again
            if not self.play_again():
                print("\nThank you for playing The Crystal Cave Quest!")
                print("May your adventures continue elsewhere!")
                break

if __name__ == "__main__":
    game = AdventureGame()
    game.run()