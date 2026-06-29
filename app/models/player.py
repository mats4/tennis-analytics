from pydantic import BaseModel

class PlayerCreate(BaseModel):
    name: str
    country: str
    age: int


class Player(BaseModel):
    id: int
    name: str
    country: str
    age: int