from pathlib import Path

from rag.retriever import RAGRetriever


def test_rag_knowledge_retrieval():

    project_root = Path(__file__).resolve().parent.parent

    knowledge_directory = (
        project_root / "data" / "knowledge"
    )

    rag = RAGRetriever()

    result = rag.build_knowledge_base(
        knowledge_directory
    )

    assert result["total_documents"] > 0

    rag.load_knowledge_base()

    results = rag.retrieve(
        "How can I build a responsive website using CSS?",
        top_k=3
    )

    assert len(results) > 0

    assert any(
        "CSS" in item["text"]
        or "responsive" in item["text"].lower()
        for item in results
    )