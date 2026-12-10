from abc import ABC,abstractmethod
from dataclasses import dataclass


@dataclass
class GameEvent:
    type:str
    payload:dict
    
class Observer(ABC):
    @abstractmethod
    def on_event(self,event:GameEvent)->None:
    
        class EventBus:
            def __init__(self):
                self._Observers:list[Observer]=[]  
                
            def Subscribe(self,observer:Observer)->None:
                self._Observers.append(observer)  
                
            def publish(self,event:GameEvent)->None:
                for obs in self._Observers:
                    obs.on_event(event)
                    
        class CombatLogger(Observer):
            def on_event(self, event:GameEvent)->None:
                print(f"[LOG] {event.type}: {event.payload}")
            
        class AchivementTracker(Observer):
            def __init__(self):
                self.unlocked:set[str] = set()
                
                
            def on_event(self, event:GameEvent)->None:
                if event.type == "Enemy_Defeated" and "First Blood" not in self.unlocked:
                    self.unlocked.add("First Blood")
                    print("🏆 Achievement unlocked: First Blood!")
                    
            
        
    