class Boss:
    '''
    Attributes and combat actions for the werewolf boss.
    '''
    def __init__(self):
        self.character = "Werewolf"
        self.total_hp = 300
        self.current_hp = self.total_hp
        self.dmg = 25

    @property
    def is_alive(self) -> bool:
        return self.current_hp > 0

    def take_dmg(self, amount: int) -> int:
        '''
        Take damage from player.
        '''
        actual_dmg = min(self.current_hp, max(0, int(amount)))
        self.current_hp -= actual_dmg
        return actual_dmg

    def abilities(self, target) -> int:
        '''
        Use the werewolf's basic attack against the player.
        '''
        return target.take_dmg(self.dmg)
