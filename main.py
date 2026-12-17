import random


def load_list(filename):
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    # TODO 1: return a list where every line has been cleaned with .strip()
    #
    # EXAMPLE:
    #   fruits = []
    #   for line in lines:
    #       fruits.append(line.strip())
    #   return fruits


def calculate_attack(weapon):
    # TODO 2: return the damage - it must depend on the LENGTH of the weapon's name
    #
    # EXAMPLE:
    #   def word_points(word):
    #       return 5 + len(word)


heroes = load_list("heroes.txt")
villains = load_list("villains.txt")
weapons = load_list("weapons.txt")

hero = random.choice(heroes)
villain = random.choice(villains)

# TODO 3: choose TWO DIFFERENT weapons
#
# EXAMPLE:
#   first, second = random.sample(colors, 2)
hero_weapon = ...
villain_weapon = ...

hero_health = 100
villain_health = 100

print(f"{hero} ({hero_weapon}) vs {villain} ({villain_weapon})")

# TODO 4: the loop must continue while BOTH characters have health above 0
#
# EXAMPLE:
#   while a > 0 and b > 0:
while ...:
    damage = calculate_attack(hero_weapon)
    villain_health -= damage
    print(f"{hero} hits with {hero_weapon} for {damage}. {villain} health: {villain_health}")

    # TODO 5: if the villain's health is 0 or less, stop the loop
    #
    # EXAMPLE:
    #   if a <= 0:
    #       break

    damage = calculate_attack(villain_weapon)
    hero_health -= damage
    print(f"{villain} hits with {villain_weapon} for {damage}. {hero} health: {hero_health}")

# TODO 6: announce the winner
#
# EXAMPLE:
#   if a > 0:
#       print("A won!")
#   else:
#       print("B won!")
