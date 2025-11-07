from src.players.adapters.repository.player_repository import PlayerRepository
from src.players.models.player import Player
from src.utilities.embedding_model import EmbeddingModel
from src.utilities.players_generation import PlayersGenerator
from src.utilities.vector_index import VectorIndex

class PlayerService:
    def __init__(self):
        self.players_repository = PlayerRepository()
        self.embedding_model = EmbeddingModel()
        self.vector_index = VectorIndex()
    
    async def vectorize_player(self,player:Player):
        return EmbeddingModel().get_embedding(player)
    
    async def create_random_players(self):
        players = PlayersGenerator().generate_players()

        # Guardar en DB
        await self.players_repository.save_players(players)
        created_players= await self.players_repository.get_all_players()
        
        # Generar embeddings y agregarlos al índice FAISS
        for player in created_players:
            embedded_player = self.embedding_model.get_embedding(player)
            self.vector_index.add_player(player.id, embedded_player)

        return created_players

