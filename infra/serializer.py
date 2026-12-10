from domain.classes import Warrior,Mage,Cleric

_CLASS_MAP = {"Warrior":Warrior,"Mage":Mage,"Cleric":Cleric}


def Character_to_dict(character)->dict:
    return {
        "type":type(character).__name__,
        "name":character.name,
        "health":character.health,
        "attack_power":character.attack_power,
    }
def Character_from_dict(data:dict):
    cls = _CLASS_MAP[data["type"]]
    character = cls(data["name"])
    
    # We briefly bypass encapsulation to restore exactly what was saved
    character._health = data["health"]
    character.attack_power = data["attack_power"]
    return character    