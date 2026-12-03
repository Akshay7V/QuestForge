from domain.exceptions import InventoryEmptyError
from domain.item import Usable 
class inventory:
    
    
    def __init__(self):
        self._item:list[Usable] = []
        
    def add(self,item:Usable)->str:
        self._item.append(item)
        return f"{item.name} added to inventory!"
        
    def use(self,index:int,target)->str:
        if not self._item:
            raise InventoryEmptyError("inventory is empty")
        if index < 0 or index >= len(self._item):
            raise IndexError("invalid item slot")
        item = self._item.pop(index)
        return item.apply(target)
       
        
    
    def list_item(self)->list[str]:
        return [type(i).__name__ for i in self._item]
