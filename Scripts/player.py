from .items import Inventory

class Player:
    '''
    Attributes and actions for the player character.
    '''
    def __init__(self):
        self.character = "Knight"
        self.total_hp = 100
        self.current_hp = self.total_hp
        self.dmg = 50
        self.inventory = Inventory(hp_potions=2, defense_potions=2)
        self.defense_active = False
        self.defense_turns = 0

    @property
    def is_alive(self) -> bool:
        return self.current_hp > 0

    def attack(self, target) -> int:
        '''
        Perform the player's one available attack.
        '''
        return target.take_dmg(self.dmg)

    # Retain the original method name as a convenient alias for the attack.
    def abilities(self, target) -> int:
        return self.attack(target)

    def heal(self, amount: int) -> int:
        '''
        Restore health without exceeding the player's maximum.
        '''
        previous_hp = self.current_hp
        self.current_hp = min(self.total_hp, self.current_hp + max(0, amount))
        return self.current_hp - previous_hp

    def take_dmg(self, amount: int) -> int:
        '''
        Take damage from boss. Reduce damage when defense potion is active.
        '''
        incoming_dmg = max(0, int(amount))
        if self.defense_turns > 0:
            incoming_dmg = (incoming_dmg + 1) // 2
            self.defense_turns -= 1
            self.defense_active = self.defense_turns > 0

        actual_dmg = min(self.current_hp, incoming_dmg)
        self.current_hp -= actual_dmg
        return actual_dmg
