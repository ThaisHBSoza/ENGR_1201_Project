# Needed for circular imports
from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .player import Player

class Potion:
    '''
    Base class shared by the player's consumable potions.
    '''
    def __init__(self, name: str, quantity: int):
        self.name = name
        self.quantity = max(0, int(quantity))

    @property
    def available(self) -> bool:
        return self.quantity > 0

class HealthPotion(Potion):
    '''
    Restore up to 50 points of the player's health.
    '''
    def __init__(self, quantity: int = 2, healing_amount: int = 50):
        super().__init__("Health Potion", quantity)
        self.quantity = 2
        self.healing_amount = 50

    def use(self, player: Player) -> tuple[bool, str]:
        '''
        Use the potion and restore the player's health.
        '''
        # Potion not available
        if not self.available:
            return False, ""
        # Potion is not activated
        if player.current_hp >= player.total_hp:
            return False, ""

        healed = player.heal(self.healing_amount)
        self.quantity -= 1
        return True, f"You restored {healed} health."


class DefensePotion(Potion):
    '''
    Reduce incoming attack damage by half for three turns.
    '''
    def __init__(self, quantity: int = 2):
        super().__init__("Defense Potion", quantity)

    def use(self, player: Player) -> tuple[bool, str]:
        '''
        Activate defense for the next three incoming attacks.
        '''
        # Potion not available
        if not self.available:
            return False, ""
        # Potion is not activated
        if player.defense_active:
            return False, ""
        
        player.defense_active = True
        player.defense_turns = 3
        self.quantity -= 1
        return True, "Take 1/2 damage for three turns."


class Inventory:
    '''
    The player's starting supply of consumable items.
    '''
    def __init__(self, hp_potions: int = 2, defense_potions: int = 2):
        self.hp_potion = HealthPotion(hp_potions)
        self.defense_potion = DefensePotion(defense_potions)

    @property
    def hp_potions(self) -> int:
        return self.hp_potion.quantity

    @property
    def defense_potions(self) -> int:
        return self.defense_potion.quantity

    def use(self, item: str, player: Player) -> tuple[bool, str]:
        '''
        Use a potion by its display name or short action name.
        '''
        norm = item.strip().lower().replace("_", " ")
        if norm in ("health", "health potion"):
            return self.hp_potion.use(player)
        if norm in ("defense", "defence", "defense potion", "defence potion"):
            return self.defense_potion.use(player)
        return False, ""
