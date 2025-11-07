
from fastapi import FastAPI
from src.players.adapters.controller import player_controller

app = FastAPI()

app.include_router(player_controller.router)

@app.get("/")
def read_root():
    return {"message": "Hola FastAPI!"}