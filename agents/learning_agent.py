from pathlib import Path

from rag.resources import get_shared_rag_retriever
from rag.generator import GeminiGenerator


class LearningAgent:

    def __init__(self):

        self.retriever = get_shared_rag_retriever()
        self.generator = GeminiGenerator()

        self.knowledge_directory = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "knowledge"
        )

        self.initialized = False

    # =========================================
    # INITIALIZE KNOWLEDGE BASE
    # =========================================

    def initialize(self):

        self.retriever.load_knowledge_base()

        self.initialized = True

    # =========================================
    # TEACH A SKILL
    # =========================================

    def teach(
        self,
        skill,
        question=None,
        target_career=None,
        experience_level="Beginner"
    ):

        if not skill or not skill.strip():
            raise ValueError("Skill name is required.")

        if not self.initialized:
            self.initialize()

        if not question:
            question = (
                f"Teach me {skill} with a simple explanation, "
                "practical examples and a hands-on exercise."
            )

        # Retrieve relevant knowledge
        search_query = f"{skill}: {question}"

        retrieved_documents = self.retriever.retrieve(
    search_query,
    top_k=3
)

        if not retrieved_documents:

            return {
                "skill": skill,
                "answer": (
                    "No relevant learning material was found. "
                    "Please add resources for this skill."
                ),
                "sources": [],
                "success": False
            }

        # Generate personalized explanation
        answer = self.generator.generate(
            question=question,
            retrieved_documents=retrieved_documents,
            learner_context={
                "skill": skill,
                "target_career": target_career,
                "experience_level": experience_level
            }
        )

        return {
            "skill": skill,
            "answer": answer,
            "sources": list({
                document["source"]
                for document in retrieved_documents
            }),
            "success": True
        }