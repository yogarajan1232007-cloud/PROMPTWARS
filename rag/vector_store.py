import json
from pathlib import Path

import faiss
import numpy as np


class FAISSVectorStore:

    def __init__(self, dimension=384):

        self.dimension = dimension

        self.index = faiss.IndexFlatIP(dimension)

        self.documents = []

    def add_documents(self, documents, embeddings):

        embeddings = np.asarray(
            embeddings,
            dtype=np.float32
        )

        if embeddings.ndim != 2:
            raise ValueError("Embeddings must be a 2D array.")

        if embeddings.shape[1] != self.dimension:
            raise ValueError("Embedding dimension mismatch.")

        if len(documents) != len(embeddings):
            raise ValueError(
                "Documents and embeddings count mismatch."
            )

        if not np.isfinite(embeddings).all():
            raise ValueError("Embeddings contain invalid values.")

        faiss.normalize_L2(embeddings)

        self.index.add(embeddings)

        self.documents.extend(documents)

    def search(self, query_embedding, top_k=5):

        if self.index.ntotal == 0:
            return []

        query_embedding = np.asarray(
            query_embedding,
            dtype=np.float32
        ).reshape(1, -1)

        if query_embedding.shape[1] != self.dimension:
            raise ValueError("Query embedding dimension mismatch.")

        faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(
            query_embedding,
            min(top_k, self.index.ntotal)
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index == -1:
                continue

            results.append({
                **self.documents[index],
                "similarity": round(float(score), 4)
            })

        return results

    def save(self, directory):

        directory = Path(directory)

        directory.mkdir(
            parents=True,
            exist_ok=True
        )

        faiss.write_index(
            self.index,
            str(directory / "knowledge.faiss")
        )

        with open(
            directory / "documents.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.documents,
                file,
                indent=4,
                ensure_ascii=False
            )

    def load(self, directory):

        directory = Path(directory)

        index_path = directory / "knowledge.faiss"
        documents_path = directory / "documents.json"

        if not index_path.exists() or not documents_path.exists():
            raise FileNotFoundError(
                "Saved FAISS index or document metadata not found."
            )

        self.index = faiss.read_index(str(index_path))

        with open(
            documents_path,
            "r",
            encoding="utf-8"
        ) as file:

            self.documents = json.load(file)

        if self.index.ntotal != len(self.documents):
            raise ValueError(
                "Vector index and document metadata are inconsistent."
            )