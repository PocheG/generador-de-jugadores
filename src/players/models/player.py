
from pydantic import BaseModel
class Player(BaseModel):
    id:int
    category:str
    elo:int
    age_range:list[int]
    gender_preference:str
    location:dict
    time_slots:list[int]
    required_slots:int