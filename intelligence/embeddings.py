from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_embedding_model():
    """
    Load the SentenceTransformer model only once.

    All SkillEmbeddingEngine instances share this model.
    """

    print("Loading shared SkillMind embedding model...")

    model = SentenceTransformer(
        MODEL_NAME,
        local_files_only=True
    )

    model.eval()

    print("Shared embedding model loaded successfully.")

    return model


class SkillEmbeddingEngine:

    def __init__(self):
        self.model = load_embedding_model()

    def encode(self, texts):

        if not texts:
            return np.empty((0, 384), dtype=np.float32)

        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False
        )

    def compare(self, query, candidates):

        if not candidates:
            return np.array([], dtype=np.float32)

        query_embedding = self.encode([query])
        candidate_embeddings = self.encode(candidates)

        # Normalized embeddings make dot product equivalent
        # to cosine similarity.
        scores = np.dot(
            candidate_embeddings,
            query_embedding[0]
        )

        return scores