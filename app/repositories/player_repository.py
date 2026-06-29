from typing import Protocol

from app.models.player import Player, PlayerCreate


class PlayerRepository(Protocol):

    def get_all(self) -> list[Player]:
        ...

    def create(self, player: PlayerCreate) -> Player:
        ...

class InMemoryPlayerRepository:

    def __init__(self):
        self._players = [
            Player(
                id=1,
                name="Roger Federer",
                country="Switzerland",
                age=43,
            ),
            Player(
                id=2,
                name="Carlos Alcaraz",
                country="Spain",
                age=23,
            ),
        ]

    def get_all(self) -> list[Player]:
        return self._players

    def create(self, player: PlayerCreate) -> Player:

        new_player = Player(
            id=len(self._players) + 1,
            name=player.name,
            country=player.country,
            age=player.age,
        )

        self._players.append(new_player)

        return new_player