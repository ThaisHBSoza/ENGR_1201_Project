from dataclasses import dataclass, field
from .boss import Boss
from .player import Player

@dataclass
class TurnResult:
    '''
    Information the battle scene needs to display after a turn.
    '''
    msgs: list[str] = field(default_factory=list)
    boss_hit: bool = False
    player_hit: bool = False
    turn_taken: bool = False


class BattleSystem:
    '''
    Resolve player actions and the werewolf's counterattack.
    '''
    def __init__(self, player: Player | None = None, boss: Boss | None = None):
        self.player = player if player is not None else Player()
        self.boss = boss if boss is not None else Boss()

    @property
    def outcome(self) -> str | None:
        if not self.boss.is_alive:
            return "won"
        if not self.player.is_alive:
            return "lost"
        return None

    def perform_action(self, action: str) -> TurnResult:
        '''
        Perform one player action, followed by a boss counterattack.
        '''
        result = TurnResult()
        if self.outcome is not None:
            return result

        # Player action logic
        if action == "attack":
            dmg = self.player.attack(self.boss)
            result.boss_hit = dmg > 0
            result.turn_taken = True
        elif action == "health":
            used, msg = self.player.inventory.use("health", self.player)
            result.msgs.append(msg)
            result.turn_taken = used
        elif action == "defense":
            used, msg = self.player.inventory.use("defense", self.player)
            result.msgs.append(msg)
            result.turn_taken = used
        else:
            return result

        if not result.turn_taken:
            return result

        # A defeated boss cannot counterattack.
        if self.boss.is_alive:
            dmg = self.boss.abilities(self.player)
            result.player_hit = dmg > 0

        return result
