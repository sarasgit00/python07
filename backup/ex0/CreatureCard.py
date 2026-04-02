from Python07.backup.ex0.Card import Card


class CreatureCard(Card):
    def __init__(
        self, name: str, cost: int, rarity: str, attack: int, health: int
    ) -> None:
        super().__init__(name, cost, rarity)
        self.attack = attack
        self.health = health

    def play(self, game_state: dict) -> dict:
        return {
            "card": self.name,
            "mana_cost": self.cost,
            "action": "summon",
            "description": "Creature placed on the battlefield",
        }

    def attack_target(self, target: str) -> dict:
        return {
            "attacker": self.name,
            "target": target,
            "damage": self.attack,
            "resolved": True,
        }

    def get_card_info(self) -> dict:
        base_info = super().get_card_info()
        creature_info = {
            "type": "Creature",
            "attack": self.attack,
            "health": self.health,
        }
        return {**base_info, **creature_info}
