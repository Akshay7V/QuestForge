# from domain.character import Character
# from domain.classes import Warrior,Mage,Cleric,Rouge
# from domain.battle import run_special_round,total_party_damage
# from domain.exceptions import QuestForgeError,InventoryEmptyError
# from domain.inventory import inventory
# from domain.items import HealthPotion
# from patterns.creational import CharacterFactory,EnemyBuilder
# from patterns.singleton import GameManager
# from patterns.decorators import RageBuff ,PoisonDebuff
# from patterns.facade import QuestForgeAPI
# from infra.save_adapter import SaveAdapter,JsonFileAdapter
# # if __name__ == "__main__":
# #     # hero = Character("Aria",100,15)
    
# #     # goblin = Character("Goblin",50,5)
    

# #     # print(hero.describe())
# #     # print(goblin.describe())
    

# #     # hero.attack(goblin)
# #     # hero.take_damage(10)
# #     # print(f"hero got damage and balance health {hero.health} ")
# #     # hero.heal_amount(5)
# #     # print(f"hero healed and balance health is {hero.health}")
# #     # print(goblin.describe())
    
# #     print("---------------------------------------------------------------------------")
# #     warrior = Warrior("Bram")
# #     mage = Mage("Sylla")
# #     cleric = Cleric("Kade")
# #     inv = inventory()
    
# #     try:     
# #         mage.special_ability(warrior)
# #         mage.special_ability(warrior)
# #         mage.special_ability(warrior) 
        
# #     except QuestForgeError as e:
# #         print(f"Action failed: {e}")
# #         potion = HealthPotion("Small Potion",20)
# #         inv.add(potion)
# #         print(inv.list_item())  # Output: ['HealthPotion']
       

        
# #     try:
# #         inv.use(0,warrior)
# #         print(inv.list_item()) 
# #         inv.use(1,warrior)
# #     except InventoryEmptyError as f:
# #         print(f"Action failed f : {f}")
        
        
# #     print(f"Bram HP:{warrior.health},sylla HP: {mage.health}")
# #     print("---------------------------------------------------------------------------")
# #     print(f"{cleric.name} heals {warrior.name} for {cleric.health} Hp!Now,{warrior.name} have {warrior.health}Hp!")
# #     print("---------------------------------------------------------------------------")

# if __name__ == "__main__":
#         party = [Warrior("Bram"),Mage("Sylla"),Rouge("d.cruse"),Cleric("Kade")]
#         dummy = Warrior("training Dummy")
#         print("---------------------------------------------------------------------------")
#         print("---------------------------------------------------------------------------")
#         warrior = Warrior("Bram")
#         mage = Mage("Sylla")
#         cleric = Cleric("Kade")
#         inv = inventory()
            
#         try:     
#                 mage.special_ability(warrior)
#                 mage.special_ability(warrior)
#                 mage.special_ability(warrior) 
                
#         except QuestForgeError as e:
#                 print(f"Action failed: {e}")
#                 potion = HealthPotion("Small Potion",20)
#                 inv.add(potion)
#                 print(inv.list_item())  # Output: ['HealthPotion']
               
        
                
#         try:
#                 inv.use(0,warrior)
#                 print(inv.list_item()) 
               
#         except InventoryEmptyError as f:
#                 print(f"Action failed f : {f}")
                
                
#         print(f"Bram HP:{warrior.health},sylla HP: {mage.health}")
#         print("---------------------------------------------------------------------------")
#         print(f"{cleric.name} heals {warrior.name} for {cleric.health} Hp!Now,{warrior.name} have {warrior.health}Hp!")
#         print("---------------------------------------------------------------------------")
            
            
            
#         for member in party:
#             run_special_round(member,dummy)
#             print(f"Dummy HP : {dummy.health}\n")
#             warrior.special_ability(dummy)
            
#             print("---------------------------------------------------------------------------")        
#                  # Replace the `for member1 in party:` loop with just this:
#             total_party_damage(party, dummy)
#             print(f"total Dummy HP : {dummy.health}\n")
            
            
#             # Using Factory
#         player = CharacterFactory.create("mage", "Sylla")
            
# # Using Builder
# boss = (EnemyBuilder("Dragon")
#         .with_health(500)
#         .with_attack(50)
#         .with_loot(HealthPotion())
#         .build())


# print(f"Created {player.name} (HP: {player.health})")
# print(f"Created {boss.name} (HP: {boss.health})")

            
# manager1 = GameManager()
# manager1.difficulty = "medium"
# manager2 = GameManager()
# manager2.turn_count = 2
# print("ID 1:", id(manager1))
# print("ID 2:", id(manager2))
# print(f"manager1 dificulty:{manager1.difficulty}")
# print(f"Manager 2 start new game : {manager2.turn_count}") 
# print(f"Are they the same object? {manager1 is manager2}")
    
    
    
# hero =Warrior("Bram")
# print(f"Base attack: {hero.attack_power}")

# # Wrap the hero in a RageBuff
# raging_hero = RageBuff(hero)
# print(f"Raging attack: {raging_hero.attack_power}")

# # Wrap the raging hero in a PoisonDebuff (Stacking!)
# poisoned_raging_hero = PoisonDebuff(raging_hero)
# print(f"Still raging attack: {poisoned_raging_hero.attack_power}")

# # Trigger the poison
# print(poisoned_raging_hero.tick())
# print(f"HP after poison: {poisoned_raging_hero.health}")
    
    
   
# warrior = Warrior("Bram")
# mage = Mage("Merlin")
# cleric = Cleric("Clara")
# party = [warrior, mage, cleric]

# warrior.take_damage(20)
# mage.take_damage(15)
# cleric.take_damage(10)

# for member in party:
#   print(f"Before save -> {member.name}: {member.health} HP")

# # 3. Save the party via your API/facade object
# adapter = JsonFileAdapter("save.json")
# api = QuestForgeAPI(adapter)
# api.manager.party = party
# api.save()
# print("Party saved successfully!")
    
    
    
    
from patterns.facade import QuestForgeAPI
from infra.save_adapter import JsonFileAdapter
from patterns.state import BattleStateMachine, BattleState
from patterns.strategy import AggressiveAI
from patterns.command import AttackCommand, CommandHistory
from patterns.observer import EventBus, CombatLogger, AchievementTracker, GameEvent
from patterns.creational import EnemyBuilder
from domain.exceptions import QuestForgeError
from domain.items import HealthPotion

def main():
    api = QuestForgeAPI(JsonFileAdapter())
    api.new_game([("warrior", "Bram"), ("mage", "Sylla")])


    # enemy = (EnemyBuilder().with_name("Orc Chief").with_health(150).with_attack(20).with_loot(["GreatAxe"]).build())
    enemy1 = (
    EnemyBuilder()
    .with_name("Orc Chief")
    .with_health(150)
    .with_attack(20)
    .with_loot(HealthPotion("Orc Potion", 30))  # Pass an Item object, NOT a list!
    .build())


    enemy2 = (
    EnemyBuilder()
    .with_name("Goblin Shaman")
    .with_health(90)
    .with_attack(14)
    .with_loot(HealthPotion("Mana Draught", 20))
    .build())
    
    enemy = [enemy1,enemy2]
    for e in enemy:
        e.ai_strategy = AggressiveAI()


    bus = EventBus()
    bus.Subscribe(CombatLogger())
    tracker = AchievementTracker()
    bus.Subscribe(tracker)


    history = CommandHistory()
    battle = BattleStateMachine()
    battle.transition(BattleState.PLAYER_TURN)


    party = api.manager.party
    round_num = 0


    # while battle.state not in (BattleState.VICTORY, BattleState.DEFEAT):
    #     round_num += 1
    #     print(f"\n--- Round {round_num} ---")
        
    #     if battle.state == BattleState.PLAYER_TURN:
    #         for member in party:
    #             try:
    #                 history.run(AttackCommand(member, enemy))
    #             except QuestForgeError as e:
    #                 print(f"Action failed: {e}")
                
    #             if not enemy.is_alive:
    #                 bus.publish(GameEvent("ENEMY_DEFEATED", {"name": enemy.name}))
    #                 break
    #         battle.transition(BattleState.ENEMY_TURN)


    #     elif battle.state == BattleState.ENEMY_TURN:
    #         if enemy.is_alive:
    #             target = enemy.ai_strategy.choose_target(party)
    #             history.run(AttackCommand(enemy, target))
    #         battle.transition(BattleState.RESOLUTION)


    #     elif battle.state == BattleState.RESOLUTION:
    #         if all(not p.is_alive for p in party):
    #             battle.transition(BattleState.DEFEAT)
    #         elif not enemy.is_alive:
    #             battle.transition(BattleState.VICTORY)
    #         else:
    #             battle.transition(BattleState.PLAYER_TURN)
    
    
    while battle.state not in (BattleState.VICTORY, BattleState.DEFEAT):
        round_num += 1
        print(f"\n--- Round {round_num} ---")

        if battle.state == BattleState.PLAYER_TURN:
            for member in party:
                if not member.is_alive:
                    continue

                living_enemies = [e for e in enemy if e.is_alive]
                if not living_enemies:
                    break

                target_enemy = living_enemies[0]
                try:
                    history.run(AttackCommand(member, target_enemy))
                except QuestForgeError as e:
                    print(f"Action failed: {e}")

                if not target_enemy.is_alive:
                    bus.publish(GameEvent("ENEMY_DEFEATED", {"name": target_enemy.name}))

            battle.transition(BattleState.ENEMY_TURN)

        elif battle.state == BattleState.ENEMY_TURN:
            for e in enemy:
                if e.is_alive and any(p.is_alive for p in party):
                    target = e.ai_strategy.choose_target(party)
                    history.run(AttackCommand(e, target))
            battle.transition(BattleState.RESOLUTION)

        elif battle.state == BattleState.RESOLUTION:
            if all(not p.is_alive for p in party):
                battle.transition(BattleState.DEFEAT)
            elif all(not e.is_alive for e in enemy):
                battle.transition(BattleState.VICTORY)
            else:
                battle.transition(BattleState.PLAYER_TURN)

    print("\nVICTORY!" if battle.state == BattleState.VICTORY else "\nDEFEAT...")
    api.save()
    print(f"Game saved. Achievements: {tracker.unlocked}")



if __name__ == "__main__":
    main()