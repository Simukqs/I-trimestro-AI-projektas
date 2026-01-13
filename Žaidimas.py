import random, sys


def generate_puzzles(count=70):
    puzzles = []

    riddles = [
    ("What has keys but can't open locks?", "piano"),
    ("What has a head and a tail but no body?", "coin"),
    ("What comes once in a minute, twice in a moment, but never in a thousand years?", "m"),
    ("What building has the most stories?", "library"),
    ]
    puzzles.extend(riddles)

    seen = set()
    while len(puzzles) < count:
        a, b = random.randint(1, 25), random.randint(1, 25)
        q = f"{a} + {b}"
        if q not in seen:
            seen.add(q)
            puzzles.append((q, str(a + b)))

    random.shuffle(puzzles)
    return puzzles

PUZZLES = generate_puzzles()
PUZZLE_INDEX = 0


class Player:
    def __init__(self):
        self.hp = 100
        self.inventory = {"Potion": 2, "Sword": 1}
        self.puzzles_solved = 0

    def heal(self):
        if self.inventory.get("Potion", 0) > 0:
            self.inventory["Potion"] -= 1
            self.hp = min(100, self.hp + 20)
            print("You heal +20 HP.")
        else:
            print("No potions left.")



def puzzle_encounter(player):
    global PUZZLE_INDEX

    while True:
        if PUZZLE_INDEX >= len(PUZZLES):
            print("Out of puzzles. You escape by default.")
            sys.exit()

        q, a = PUZZLES[PUZZLE_INDEX]
        PUZZLE_INDEX += 1

        print(" PUZZLE:")
        print(q)
        ans = input("> ").strip().lower()

        if ans == "q":
            quit_game()

        if ans == a:
            print("Correct!")
            player.puzzles_solved += 1
            reward(player)
            return
        else:
            print("Wrong. Another puzzle appears...")

def reward(player):
    drop = random.choice(["Potion", "Potion", "Sword"])
    player.inventory[drop] = player.inventory.get(drop, 0) + 1
    print(f"You received: {drop}")


def combat(player):
    enemy_hp = random.randint(25, 35)
    print("A monster emerges!")

    while enemy_hp > 0 and player.hp > 0:
        print(f"\nYour HP: {player.hp} | Enemy HP: {enemy_hp}")
        print("1. Sword Attack (8–12 dmg)")
        print("2. Potion (+20 HP)")
        print("Q. Quit")

        c = input("> ").lower()

        if c == "q":
            quit_game()
        elif c == "2":
            player.heal()
            continue
        else:
            dmg = random.randint(8, 12)

        enemy_hp -= dmg
        if enemy_hp > 0:
            player.hp -= random.randint(3, 6)

    if player.hp <= 0:
        print("You were slain.")
        sys.exit()
    else:
        print("Monster defeated.")



def npc_event(player):
    print("An old hermit speaks:")
    print("“Only wisdom breaks the forest curse.”")
    player.inventory["Potion"] += 1



def game():
    player = Player()
    print(" THE CURSED FOREST ")
    print("Solve 50 puzzles to escape. (Q to quit)")

    while player.puzzles_solved < 50:
        event = random.choices(
            ["puzzle", "story", "npc", "monster"],
            weights=[65, 20, 10, 5]
        )[0]

        if event == "puzzle":
            puzzle_encounter(player)
        elif event == "monster":
            combat(player)
        elif event == "npc":
            npc_event(player)
        else:
            print("The forest grows quieter...")

    print("YOU ESCAPED THE FOREST")

def quit_game():
    print("You leave the forest behind.")
    sys.exit()

def menu():
    while True:
        print("\n1. Start Game\n2. Quit")
        c = input("> ")
        if c == "1":
            game()
        elif c == "2":
            quit_game()

if __name__ == "__main__":
    menu()
