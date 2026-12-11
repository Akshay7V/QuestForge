from patterns.creational import CharacterFactory
from patterns.strategy import AggressiveAI
from domain.classes import Warrior


def test_factory_creates_correct_type():
    unit = CharacterFactory.create("mage","Test")
    assert type(unit).__name__ == "Mage"


def test_aggresive_ai_target_lowest_health():
    weak = Warrior("Weak");weak.take_damage(100)
    strong = Warrior("Strong")
    target = AggressiveAI().choose_target([weak,strong])
    assert target is weak
    