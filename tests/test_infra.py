from infra.save_adapter import InMemoryAdapter
from patterns.facade import QuestForgeAPI

def test_load_and_save_round_trip():
    # Use InMemoryAdapter so we don't accidentally create real files during testing!
    api = QuestForgeAPI(InMemoryAdapter())
    api.new_game([("warrior","Hero")])
    api.save()
    
    api.manager.party = []
    # simulate a fresh process wiping the memory
    api.load()
    assert api.manager.party[0].name == "Hero"