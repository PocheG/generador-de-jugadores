from fastapi import APIRouter
from src.players.services.player_service import PlayerService
from src.players.models.player import Player

router = APIRouter(prefix="/players", tags=["players"])

player_service = PlayerService()

@router.post("/")
async def post_player(player:Player):
    return await player_service.post_player(player)

@router.post("/vectorize-player")
async def vectorize_player(player:Player):
    return await player_service.vectorize_player(player)

@router.post("/random-players")
async def create_random_players():
    return await player_service.create_random_players()