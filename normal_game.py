"""normal_game.py
A simple text-based turn-based battle game.

Usage:
  python normal_game.py

Controls:
  Choose actions by entering the number shown in the menu.

This file was added to the 'test' branch by GitHub Copilot.
"""

import random
import time

class Character:
    def __init__(self, name, hp, attack, defense, heal_amount):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.heal_amount = heal_amount

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        damage = max(0, amount - self.defense)
        self.hp = max(0, self.hp - damage)
        return damage

    def do_attack(self, target):
        base = random.randint(int(self.attack * 0.7), int(self.attack * 1.3))
        return target.take_damage(base)

    def heal(self):
        amount = min(self.max_hp - self.hp, self.heal_amount)
        self.hp += amount
        return amount


def print_status(player, enemy):
    print(f"\n{player.name}: {player.hp}/{player.max_hp} HP")
    print(f"{enemy.name}: {enemy.hp}/{enemy.max_hp} HP\n")


def player_turn(player, enemy):
    print_status(player, enemy)
    print("Choose your action:")
    print("1) Attack")
    print("2) Defend (increase defense this turn)")
    print("3) Heal")
    print("4) Run")

    choice = input(
        "Enter action number (default 1): ").strip() or "1"
    if choice not in {"1", "2", "3", "4"}:
        print("Invalid choice, defaulting to Attack.")
        choice = "1"

    if choice == "1":
        dmg = player.do_attack(enemy)
        print(f"You attack and deal {dmg} damage to {enemy.name}.")
    elif choice == "2":
        # Temporarily boost defense for one enemy attack
        saved_def = player.defense
        player.defense += 3
        print("You brace for the incoming attack, increasing defense!")
        time.sleep(0.6)
        dmg = enemy.do_attack(player)
        print(f"{enemy.name} attacks while you defend and deals {dmg} damage.")
        player.defense = saved_def
        return
    elif choice == "3":
        amount = player.heal()
        print(f"You heal for {amount} HP.")
    elif choice == "4":
        # 50% chance to escape
        if random.random() < 0.5:
            print("You successfully escaped!")
            enemy.hp = 0  # treat as end of battle
        else:
            print("You failed to escape!")
    time.sleep(0.6)


def enemy_turn(player, enemy):
    if not enemy.is_alive():
        return
    # Simple AI: prefer attack, sometimes heal if low
    if enemy.hp < enemy.max_hp * 0.3 and random.random() < 0.6:
        amount = enemy.heal()
        print(f"{enemy.name} heals for {amount} HP.")
    else:
        dmg = enemy.do_attack(player)
        print(f"{enemy.name} attacks and deals {dmg} damage to you.")
    time.sleep(0.6)


def battle(player, enemy):
    print(f"A wild {enemy.name} appears!\n")
    while player.is_alive() and enemy.is_alive():
        player_turn(player, enemy)
        if enemy.is_alive() and player.is_alive():
            enemy_turn(player, enemy)

    if player.is_alive():
        print(f"\nYou defeated the {enemy.name}! Congratulations!")
    else:
        print(f"\nYou were defeated by the {enemy.name}...")


def main():
    player = Character("Hero", hp=30, attack=8, defense=2, heal_amount=6)

    # Randomize enemy archetype
    archetypes = [
        ("Goblin", 20, 6, 1, 4),
        ("Orc", 28, 9, 2, 3),
        ("Slime", 15, 4, 0, 6),
        ("Bandit", 22, 7, 1, 5),
    ]
    name, hp, atk, df, heal_amt = random.choice(archetypes)
    enemy = Character(name, hp=hp, attack=atk, defense=df, heal_amount=heal_amt)

    battle(player, enemy)


if __name__ == "__main__":
    main()
