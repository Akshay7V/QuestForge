from domain.character import Character
from domain.classes import Warrior,Mage,Cleric,Rouge
from domain.battle import run_special_round,total_party_damage
from domain.exceptions import QuestForgeError,InventoryEmptyError
from domain.inventory import inventory
from domain.items import HealthPotion
from patterns.creational import CharacterFactory,EnemyBuilder
from patterns.singleton import GameManager
from patterns.decorators import RageBuff ,PoisonDebuff
from patterns.facade import QuestForgeAPI
from infra.save_adapter import SaveAdapter,JsonFileAdapter
# if __name__ == "__main__":
#     # hero = Character("Aria",100,15)
    
#     # goblin = Character("Goblin",50,5)
    

#     # print(hero.describe())
#     # print(goblin.describe())
    

#     # hero.attack(goblin)
#     # hero.take_damage(10)
#     # print(f"hero got damage and balance health {hero.health} ")
#     # hero.heal_amount(5)
#     # print(f"hero healed and balance health is {hero.health}")
#     # print(goblin.describe())
    
#     print("---------------------------------------------------------------------------")
#     warrior = Warrior("Bram")
#     mage = Mage("Sylla")
#     cleric = Cleric("Kade")
#     inv = inventory()
    
#     try:     
#         mage.special_ability(warrior)
#         mage.special_ability(warrior)
#         mage.special_ability(warrior) 
        
#     except QuestForgeError as e:
#         print(f"Action failed: {e}")
#         potion = HealthPotion("Small Potion",20)
#         inv.add(potion)
#         print(inv.list_item())  # Output: ['HealthPotion']
       

        
#     try:
#         inv.use(0,warrior)
#         print(inv.list_item()) 
#         inv.use(1,warrior)
#     except InventoryEmptyError as f:
#         print(f"Action failed f : {f}")
        
        
#     print(f"Bram HP:{warrior.health},sylla HP: {mage.health}")
#     print("---------------------------------------------------------------------------")
#     print(f"{cleric.name} heals {warrior.name} for {cleric.health} Hp!Now,{warrior.name} have {warrior.health}Hp!")
#     print("---------------------------------------------------------------------------")

if __name__ == "__main__":
        party = [Warrior("Bram"),Mage("Sylla"),Rouge("d.cruse"),Cleric("Kade")]
        dummy = Warrior("training Dummy")
        print("---------------------------------------------------------------------------")
        print("---------------------------------------------------------------------------")
        warrior = Warrior("Bram")
        mage = Mage("Sylla")
        cleric = Cleric("Kade")
        inv = inventory()
            
        try:     
                mage.special_ability(warrior)
                mage.special_ability(warrior)
                mage.special_ability(warrior) 
                
        except QuestForgeError as e:
                print(f"Action failed: {e}")
                potion = HealthPotion("Small Potion",20)
                inv.add(potion)
                print(inv.list_item())  # Output: ['HealthPotion']
               
        
                
        try:
                inv.use(0,warrior)
                print(inv.list_item()) 
               
        except InventoryEmptyError as f:
                print(f"Action failed f : {f}")
                
                
        print(f"Bram HP:{warrior.health},sylla HP: {mage.health}")
        print("---------------------------------------------------------------------------")
        print(f"{cleric.name} heals {warrior.name} for {cleric.health} Hp!Now,{warrior.name} have {warrior.health}Hp!")
        print("---------------------------------------------------------------------------")
            
            
            
        for member in party:
            run_special_round(member,dummy)
            print(f"Dummy HP : {dummy.health}\n")
            warrior.special_ability(dummy)
            
            print("---------------------------------------------------------------------------")        
                 # Replace the `for member1 in party:` loop with just this:
            total_party_damage(party, dummy)
            print(f"total Dummy HP : {dummy.health}\n")
            
            
            # Using Factory
        player = CharacterFactory.create("mage", "Sylla")
            
# Using Builder
boss = (EnemyBuilder("Dragon")
        .with_health(500)
        .with_attack(50)
        .with_loot(HealthPotion())
        .build())


print(f"Created {player.name} (HP: {player.health})")
print(f"Created {boss.name} (HP: {boss.health})")

            
manager1 = GameManager()
manager1.difficulty = "medium"
manager2 = GameManager()
manager2.turn_count = 2
print("ID 1:", id(manager1))
print("ID 2:", id(manager2))
print(f"manager1 dificulty:{manager1.difficulty}")
print(f"Manager 2 start new game : {manager2.turn_count}") 
print(f"Are they the same object? {manager1 is manager2}")
    
    
    
hero =Warrior("Bram")
print(f"Base attack: {hero.attack_power}")

# Wrap the hero in a RageBuff
raging_hero = RageBuff(hero)
print(f"Raging attack: {raging_hero.attack_power}")

# Wrap the raging hero in a PoisonDebuff (Stacking!)
poisoned_raging_hero = PoisonDebuff(raging_hero)
print(f"Still raging attack: {poisoned_raging_hero.attack_power}")

# Trigger the poison
print(poisoned_raging_hero.tick())
print(f"HP after poison: {poisoned_raging_hero.health}")
    
    
   
warrior = Warrior("Bram")
mage = Mage("Merlin")
cleric = Cleric("Clara")
party = [warrior, mage, cleric]

warrior.take_damage(20)
mage.take_damage(15)
cleric.take_damage(10)

for member in party:
  print(f"Before save -> {member.name}: {member.health} HP")

# 3. Save the party via your API/facade object
adapter = JsonFileAdapter("save.json")
api = QuestForgeAPI(adapter)
api.manager.party = party
api.save()
print("Party saved successfully!")
    