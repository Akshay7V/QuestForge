from abc import ABC ,abstractmethod

class item(ABC):
    @abstractmethod
    def __init__(self, name: str):
        self.name = name
        
class Usable(item,ABC):
    @abstractmethod
    def apply(self,Character)->str:
          """Apply a consumable item's effect."""
          pass

 
class Equippable(ABC):
    @abstractmethod
    def equip(self,Character)->str:
        """Equip an item for persistent stat changes."""
        pass
    