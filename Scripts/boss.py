from player import Player

class Boss:
    '''
    Attributes and global configurations for our boss.
    '''
    def __init__(self):
        self.character = "werewolf"
        self.total_health = 300
        self.current_health = 300
        self.damage = 25
    
    def abilities(target: Player):
        return