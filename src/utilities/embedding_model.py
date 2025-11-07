from sentence_transformers import SentenceTransformer
from src.players.models.player import Player

class EmbeddingModel:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def _build_text_representation(self, player: Player) -> str:
        return (
            f"Un jugador de la categoria {player.category}, posee un elo de ${player.elo}. "
            f"Preferiria jugar con un jugador entre las edades ${player.age_range} y del genero ${player.gender_preference}."
            f"Se encuentra en la ubicación ${player.location} y puede jugar en los horarios ${player.time_slots}"
        )

    def get_embedding(self, player: Player):
        description = self._build_text_representation(player)
        return self.model.encode(description).tolist()