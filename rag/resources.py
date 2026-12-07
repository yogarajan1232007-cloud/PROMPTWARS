from functools import lru_cache

from rag.retriever import RAGRetriever


@lru_cache(maxsize=1)
def get_shared_rag_retriever():

    print("Initializing shared SkillMind RAG retriever...")

    retriever = RAGRetriever()

    print("Shared RAG retriever created successfully.")

    return retriever