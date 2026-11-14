from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class SkillEmbeddingEngine:

    def __init__(self):

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def encode(self, texts):

        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

    def compare(self, query, candidates):

        query_embedding = self.encode([query])

        candidate_embeddings = self.encode(candidates)

        scores = cosine_similarity(
            query_embedding,
            candidate_embeddings
        )[0]

        return scores