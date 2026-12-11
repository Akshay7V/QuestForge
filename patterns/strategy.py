from abc import ABC,abstractmethod
import random


class AIStrategy(ABC):
    @abstractmethod
    def choose_target(self,enemies:list)->None:
        pass
        
class AggressiveAI(AIStrategy):
            def choose_target(self, enemies:list):
                return min(enemies,key=lambda c:c.health)
            
class RandomAI(AIStrategy):
    def choose_target(self, enemies:list):
        return random.choice(enemies)
            