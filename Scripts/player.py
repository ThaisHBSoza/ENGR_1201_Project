from boss import Boss
from items import health_potion, defense_potion

class Player:
    '''
    Attributes and global configurations for our player.
    '''
    def __init__(self, name_input):
        self.name = str(name_input)
        self.character = "knight"
        self.total_health = 100
        self.current_health = 100
        self.damage = 50
        self.inventory = None #TODO: make classes/function for potions (healing)
    
    def abilities(target: Boss):
        
        return
    
    def inventory(item: str):
        if item == "":
            health_potion()
        elif item == "":
            defense_potion()