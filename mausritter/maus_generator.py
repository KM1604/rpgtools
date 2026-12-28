from mouse_attributes import (
    backgrounds,
    coat_color,
    coat_pattern,
    names_first,
    names_last,
    negative_traits,
    physical_detail,
    positive_traits,
)
from random import choice, randint


def roll_attribute():
    rolls = []
    for r in range(3):
        rolls.append(randint(1, 6))
    attribute = 0
    for t in sorted(rolls)[1:]:
        attribute += t
    return attribute


class character:
    def __init__(self):
        self.flaw = choice(negative_traits)
        self.virtue = choice(positive_traits)
        self.first_name = choice(names_first)
        self.last_name = choice(names_last)
        self.hp = randint(1, 6)
        self.pips = randint(1, 6)
        self.strength = roll_attribute()
        self.dexterity = roll_attribute()
        self.willpower = roll_attribute()
        self.background = backgrounds.get(str(self.hp) + str(self.pips))
        self.coat = f"{choice(coat_pattern)} {choice(coat_color)}."
        self.detail = choice(physical_detail)

    def display_character(self):
        print(f"name     : {self.first_name} {self.last_name}")
        print(f"HP       : {self.hp}/{self.hp}")
        print(f"pips     : {self.pips}")
        print(f"Strength : {self.strength}")
        print(f"Dexterity: {self.dexterity}")
        print(f"Willpower: {self.willpower}")
        print(f"They are {self.virtue} and {self.flaw}.")
        print(f"Their coat is {self.coat}.")
        print(f"They have a {self.detail}.")
        print(f"They seem to be a {self.background.get('background')}.")
        print(
            f"They have a {self.background.get('item_a')} and/or {self.background.get('item_b')}."
        )


def main():
    new_npc = character()
    new_npc.display_character()


if __name__ == "__main__":
    main()
