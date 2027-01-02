import tomlkit

from random import choice, randint

with open('maus_cfg.toml', 'r') as f:
    cfg = tomlkit.load(f)

def weather_report(season: str = 'spring'):
    roll = str(randint(1,6)+randint(1,6))
    weather = cfg.get('weather').get(season).get(roll)
    if weather != None:
        return f'{weather} in {season}' 
    else:
        return 'error: a clear day'


def encounter_roll():
    roll = randint(1,6)
    if roll==1:
        rarity = randint(1,6)
        if rarity<=3:
            return choice(cfg.get('encounters').get('common'))
        elif rarity<=5:
            return choice(cfg.get('encounters').get('uncommon'))
        elif rarity==6:
            return choice(cfg.get('encounters').get('weird_or_dangerous'))
        else:
            return False

    if roll==2:
        return 'omen or hint'
    else:
        return f'roll {roll}: The time passes uneventfully.'

def main():
    print(weather_report())
    print(encounter_roll())

if __name__ == '__main__':
    main()