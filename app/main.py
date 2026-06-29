from fastapi import FastAPI

from app.models.player import Player, PlayerCreate
from app.repositories.player_repository import (
    InMemoryPlayerRepository,
)

app = FastAPI()

repository = InMemoryPlayerRepository()


@app.get("/players", response_model=list[Player])
def get_players():
    return repository.get_all()


@app.post("/players", response_model=Player)
def create_player(player: PlayerCreate):
    return repository.create(player)