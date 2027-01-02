import os.path
import tomlkit

from pathlib import Path

with open('maus_cfg.toml', 'rb') as rb:
    maus_cfg = tomlkit.load(rb)

from mouse_attributes import (
    backgrounds,
    birthsigns,
    coat_colors,
    coat_patterns,
    names_first,
    names_last,
    negative_traits,
    neutral_traits,
    physical_details,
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
        self.flaw = choice(maus_cfg.get('traits').get('negative_traits'))
        self.neutral = choice(maus_cfg.get('traits').get('neutral_traits'))
        self.virtue = choice(maus_cfg.get('traits').get('positive_traits'))
        self.birthsign = choice(maus_cfg.get('birthsigns'))
        self.first_name = choice(maus_cfg.get('maus_names').get('names_first'))
        self.last_name = choice(maus_cfg.get('maus_names').get('names_last'))
        self.hp = randint(1, 6)
        self.pips = randint(1, 6)
        self.strength = roll_attribute()
        self.dexterity = roll_attribute()
        self.willpower = roll_attribute()
        self.background = maus_cfg.get('maus_backgrounds').get(str(self.hp) + str(self.pips))
        self.coat = f"{choice(maus_cfg.get('maus_appearance').get('coat_patterns'))} {choice(maus_cfg.get('maus_appearance').get('coat_colors'))}"
        self.detail = choice(maus_cfg.get('maus_appearance').get('physical_details'))

    def display_character(self):
        print(f"name     : {self.first_name} {self.last_name}")
        print(f"HP       : {self.hp}/{self.hp}")
        print(f"pips     : {self.pips}")
        print(f"Strength : {self.strength}")
        print(f"Dexterity: {self.dexterity}")
        print(f"Willpower: {self.willpower}")
        print(f"They are {self.virtue}, {self.neutral}, and {self.flaw}.")
        print(f"Their coat is {self.coat}.")
        print(f"They have a {self.detail}.")
        print(f"They seem to be a {self.background.get('background')}.")
        print(
            f"They have a {self.background.get('item_a')} and {self.background.get('item_b')}."
        )

    def generate_md_mouse(self):
        md_str = f"""
Faction Affiliation: 
Location:

|Maus|{self.first_name} {self.last_name}|
|---|---|
|HP|{self.hp}|
|pips|{self.pips}|
|STR| {self.strength}|
|DEX| {self.dexterity}|
|WIL| {self.willpower}|
|coat| {self.coat} |
|detail| {self.detail}|
|background|{self.background.get('background')}|
|items|{self.background.get('item_a')} and {self.background.get('item_b')}|
|birthsign|{self.birthsign}|
|virtue|{self.virtue}|
|trait|{self.neutral}|
|flaw|{self.flaw}|

Notes: 
"""
        return md_str


def main():
    new_npc = character()
    new_npc.display_character()
    md_str = new_npc.generate_md_mouse()
    md_filename = "_".join([new_npc.first_name, new_npc.last_name])
    file_path = Path(
        os.getcwd(), "maus_md", f"{new_npc.first_name}_{new_npc.last_name}.md"
    )
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w") as f:
        f.write(md_str)


if __name__ == "__main__":
    main()
