from character_attributes import (
    attributes,
    genders,
    mausritter_races,
    names_fem,
    names_masc,
    negative_traits,
    positive_traits,
    professions,
)
from random import choice, randint


class character:
    def __init__(self):
        self.characteristic = choice(attributes)
        self.flaw = choice(negative_traits)
        self.gender = choice(genders)
        self.profession = choice(professions)
        self.virtue = choice(positive_traits)

    def species(self, preferred="mouse", weight=80):
        if randint(0, 100) < weight:
            return preferred
        else:
            return choice(mausritter_races)

    def rand_name(self):
        names = []
        if self.gender != "masculine":
            for n in names_fem:
                names.append(n)
        if self.gender != "feminine":
            for n in names_masc:
                names.append(n)
        return choice(names)

    def display_character(self):
        print(f"name   : {self.rand_name()}")
        print(f"species: {self.species()}")
        print(f"gender : {self.gender}")
        print(f"they are {self.characteristic}, {self.virtue}, and {self.flaw}")
        print(f"they seem to be a {self.profession}")


def main():
    new_npc = character()
    new_npc.display_character()


if __name__ == "__main__":
    main()
