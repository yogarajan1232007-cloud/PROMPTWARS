import json

from pathlib import Path

from rag.resources import get_shared_rag_retriever
from rag.generator import GeminiGenerator


class MentorAgent:

    def __init__(self):

        self.retriever = get_shared_rag_retriever()
        self.generator = GeminiGenerator()

        self.initialized = False

        self.knowledge_directory = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "knowledge"
        )

    # =========================================
    # INITIALIZE RAG KNOWLEDGE BASE
    # =========================================

    def initialize(self):

        if self.initialized:
            return

        self.retriever.load_knowledge_base()

        self.initialized = True

    # =========================================
    # PREPARE LEARNER CONTEXT
    # =========================================

    def prepare_learner_context(
        self,
        learner_profile,
        competency_analysis,
        career_analysis,
        performance_analysis,
        learning_path,
        adaptive_analysis=None
    ):

        adaptive_analysis = adaptive_analysis or {}

        skill_insights = performance_analysis.get(
            "skill_insights", []
        )

        weak_skills = [
            {
                "skill": item["skill"],
                "score": item["latest_score"],
                "recommendation": item.get(
                    "recommendation", "Practice"
                )
            }
            for item in skill_insights
            if item.get("latest_score", 100) < 60
        ]

        return {
            "learner": learner_profile.get(
                "name", "Learner"
            ),

            "target_career": learner_profile.get(
                "target_career", "Not specified"
            ),

            "experience_level": learner_profile.get(
                "experience_level", "Beginner"
            ),

            "education": learner_profile.get(
                "education", "Not specified"
            ),

            "competency_analysis": competency_analysis,

            "career_analysis": career_analysis,

            "performance_analysis": performance_analysis,

            "weak_skills": weak_skills,

            "missing_skills": learning_path.get(
                "missing_skills", []
            ),

            "recommended_learning_order": learning_path.get(
                "recommended_order", []
            ),

            "adaptive_recommendations": adaptive_analysis.get(
                "recommendations", []
            ),

            "assessments_required": competency_analysis.get(
                "requires_assessment", 0
            )
        }

    # =========================================
    # GENERATE PERSONALIZED AI GUIDANCE
    # =========================================

    def generate_guidance(
        self,
        learner_profile,
        competency_analysis,
        career_analysis,
        performance_analysis,
        learning_path,
        adaptive_analysis=None
    ):

        learner_context = self.prepare_learner_context(
            learner_profile=learner_profile,
            competency_analysis=competency_analysis,
            career_analysis=career_analysis,
            performance_analysis=performance_analysis,
            learning_path=learning_path,
            adaptive_analysis=adaptive_analysis
        )

        learner_name = learner_context["learner"]

        career = learner_context["target_career"]

        question = f"""
Create a personalized learning and career guidance report
for this learner.

LEARNER DATA:

{json.dumps(learner_context, indent=2, default=str)}

YOUR TASK:

1. Understand the learner's current skill level.
2. Identify their strongest and weakest skills.
3. Explain their assessment performance.
4. Identify missing skills for their target career.
5. Follow the adaptive learning recommendations.
6. Create a practical weekly learning strategy.
7. Suggest suitable hands-on projects.
8. Explain how the learner can improve their career readiness.
9. Recommend the next skill to study.

IMPORTANT:

- Use actual learner data.
- Do not invent assessment scores.
- Do not claim that unverified skills are verified.
- Do not treat career compatibility as hiring probability.
- Keep recommendations realistic for the learner's experience.
- Use retrieved learning knowledge as supporting material.
- Clearly distinguish measured results from suggestions.

REPORT FORMAT:

## Personalized Learning Analysis

## Strengths

## Skills That Need Improvement

## Assessment Performance Analysis

## Career Readiness

## Adaptive Learning Strategy

## Weekly Study Plan

## Recommended Practical Projects

## Immediate Next Steps
"""

        try:

            self.initialize()

            retrieved_documents = self.retriever.retrieve(
                f"{career} personalized learning strategy "
                "skill improvement assessment career roadmap",
                top_k=5
            )

            if not retrieved_documents:

                return {
                    "success": False,
                    "learner": learner_name,
                    "target_career": career,
                    "error": "No relevant learning knowledge was retrieved.",
                    "context": learner_context
                }

            guidance = self.generator.generate(
                question=question,
                retrieved_documents=retrieved_documents,
                learner_context={
                    "target_career": career,
                    "experience_level": learner_context[
                        "experience_level"
                    ],
                    "skill": "Personalized Career Development"
                }
            )

            return {
                "success": True,
                "learner": learner_name,
                "target_career": career,
                "guidance": guidance,
                "sources": list(
                    dict.fromkeys(
                        doc["source"]
                        for doc in retrieved_documents
                    )
                ),
                "context": learner_context
            }

        except Exception as error:

            return {
                "success": False,
                "learner": learner_name,
                "target_career": career,
                "error": str(error),
                "context": learner_context
            }

    # =========================================
    # CONVERSATIONAL AI MENTOR
    # =========================================

    def answer_question(
        self,
        question,
        learner_profile,
        competency_analysis,
        career_analysis,
        performance_analysis,
        learning_path,
        adaptive_analysis=None
    ):

        if not isinstance(question, str) or not question.strip():

            return {
                "success": False,
                "error": "Please enter a valid question."
            }

        learner_context = self.prepare_learner_context(
            learner_profile=learner_profile,
            competency_analysis=competency_analysis,
            career_analysis=career_analysis,
            performance_analysis=performance_analysis,
            learning_path=learning_path,
            adaptive_analysis=adaptive_analysis
        )

        try:

            self.initialize()

            retrieved_documents = self.retriever.retrieve(
                question,
                top_k=5
            )

            if not retrieved_documents:

                return {
                    "success": False,
                    "error": "No relevant knowledge found for this question."
                }

            answer = self.generator.generate(
                question=question,
                retrieved_documents=retrieved_documents,
                learner_context={
                    "target_career": learner_context[
                        "target_career"
                    ],
                    "experience_level": learner_context[
                        "experience_level"
                    ],
                    "skill": "Personalized AI Mentoring"
                }
            )

            return {
                "success": True,
                "question": question,
                "answer": answer,
                "sources": list(
                    dict.fromkeys(
                        doc["source"]
                        for doc in retrieved_documents
                    )
                )
            }

        except Exception as error:

            return {
                "success": False,
                "error": str(error)
            }