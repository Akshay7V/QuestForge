from abc import AbC,abstractmethod
import random


class AIStrategy(ABC):
    @abstractmethod
    def choose_target(self,enemies:list)->None:
        
        class AggresiveAI(AIStrategy):
            def choose_target(self, enemies:list):
                return min(enemies,key=lambda c:c.health)
            
        class RandomAI(AIStrategy):
            def choose_target(self, enemies:list):
                return random.choice(enemies)
            