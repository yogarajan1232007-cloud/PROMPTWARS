from pathlib import Path

from intelligence.onnx_embeddings import SkillEmbeddingEngine

from rag.ingestion import DocumentIngestion
from rag.vector_store import FAISSVectorStore


class RAGRetriever:

    def __init__(self):

        self.embedding_engine = SkillEmbeddingEngine()

        self.ingestion = DocumentIngestion()

        self.vector_store = FAISSVectorStore(
            dimension=384
        )

        self.storage_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "vector_store"
        )

        self.is_loaded = False

    def build_knowledge_base(self, knowledge_directory):

        knowledge_directory = Path(knowledge_directory)

        all_documents = []

        for file_path in knowledge_directory.glob("*.txt"):

            documents = self.ingestion.load_text_file(
                file_path
            )

            all_documents.extend(documents)

        if not all_documents:
            raise ValueError(
                "No learning documents found."
            )

        texts = [
            document["text"]
            for document in all_documents
        ]

        embeddings = self.embedding_engine.encode(texts)

        self.vector_store = FAISSVectorStore(
            dimension=embeddings.shape[1]
        )

        self.vector_store.add_documents(
            all_documents,
            embeddings
        )

        self.vector_store.save(
            self.storage_path
        )

        self.is_loaded = True

        return {
            "total_documents": len(all_documents),
            "vector_dimension": embeddings.shape[1]
        }

    def load_knowledge_base(self):

        if self.is_loaded:
            return

        self.vector_store.load(
            self.storage_path
        )

        self.is_loaded = True

        print("RAG knowledge base loaded successfully.")

    def retrieve(self, query, top_k=5):

        if not self.is_loaded:
            self.load_knowledge_base()

        query_embedding = self.embedding_engine.encode(
            [query]
        )[0]

        return self.vector_store.search(
            query_embedding,
            top_k=top_k
        )
