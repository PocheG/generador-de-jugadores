import faiss
import numpy as np

class VectorIndex:
    "Inicia el modelo"
    def __init__(self, dim: int = 384):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim) 
        self.id_to_player = {}
        self.next_id = 0
    
    
    """Agrega un jugador al índice FAISS"""
    def add_player(self, player_id: int, embedding: list[float]):
        vector = np.array(embedding, dtype="float32").reshape(1, -1)
        self.index.add(vector)
        self.id_to_player[self.next_id] = player_id
        self.next_id += 1

