from langgraph.graph import StateGraph, START, END

from database.db import SessionLocal
from database.models import Learner, Assessment

from agents.agent_state import LearnerAgentState
from agents.discovery_agent import DiscoveryAgent
from agents.competency_agent import CompetencyAgent
from agents.career_agent import CareerAgent
from agents.performance_agent import PerformanceAgent
from agents.dependency_agent import DependencyAgent
from agents.learning_agent import LearningAgent
from agents.mentor_agent import MentorAgent

from intelligence.skill_analyzer import SkillAnalyzer
from intelligence.adaptive_engine import AdaptiveLearningEngine


class SkillMindOrchestrator:

    def __init__(self):

        self.discovery_agent = DiscoveryAgent()
        self.skill_analyzer = SkillAnalyzer()
        self.competency_agent = CompetencyAgent()
        self.career_agent = CareerAgent()
        self.performance_agent = PerformanceAgent()
        self.dependency_agent = DependencyAgent()
        self.learning_agent = LearningAgent()
        self.mentor_agent = MentorAgent()
        self.adaptive_engine = AdaptiveLearningEngine()

        self.graph = self._build_graph()

    # =========================================
    # BUILD LANGGRAPH WORKFLOW
    # =========================================

    def _build_graph(self):

        workflow = StateGraph(LearnerAgentState)

        workflow.add_node("load_learner", self.load_learner)
        workflow.add_node("discover_skills", self.discover_skills)
        workflow.add_node("evaluate_competencies", self.evaluate_competencies)
        workflow.add_node("match_careers", self.match_careers)
        workflow.add_node("analyze_performance", self.analyze_performance)
        workflow.add_node("create_learning_path", self.create_learning_path)
        workflow.add_node("adaptive_learning", self.adaptive_learning)
        workflow.add_node("generate_learning", self.generate_learning)
        workflow.add_node("mentor_guidance", self.mentor_guidance)
        workflow.add_node("finalize", self.finalize)

        workflow.add_edge(START, "load_learner")
        workflow.add_edge("load_learner", "discover_skills")
        workflow.add_edge("discover_skills", "evaluate_competencies")
        workflow.add_edge("evaluate_competencies", "match_careers")
        workflow.add_edge("match_careers", "analyze_performance")
        workflow.add_edge("analyze_performance", "create_learning_path")
        workflow.add_edge("create_learning_path", "adaptive_learning")

        workflow.add_conditional_edges(
            "adaptive_learning",
            self.should_generate_learning,
            {
                "generate": "generate_learning",
                "skip": "mentor_guidance"
            }
        )

        workflow.add_edge("generate_learning", "mentor_guidance")
        workflow.add_edge("mentor_guidance", "finalize")
        workflow.add_edge("finalize", END)

        return workflow.compile()

    # =========================================
    # 1. LOAD LEARNER FROM DATABASE
    # =========================================

    def load_learner(self, state):

        db = SessionLocal()

        try:

            learner = db.query(Learner).filter(
                Learner.id == state["learner_id"]
            ).first()

            if learner is None:
                raise ValueError("Learner not found.")

            profile = {
                "id": learner.id,
                "name": learner.name,
                "email": learner.email,
                "education": learner.education,
                "target_career": learner.target_career,
                "experience_level": learner.experience_level
            }

            claimed_skills = [
                skill.skill_name
                for skill in learner.skills
            ]

            projects = [
                {
                    "name": project.project_name,
                    "description": project.description or "",
                    "technologies": project.technologies or ""
                }
                for project in learner.projects
            ]

            assessments = db.query(Assessment).filter(
                Assessment.learner_id == learner.id
            ).order_by(
                Assessment.completed_at.desc()
            ).all()

            assessment_scores = {}

            for assessment in assessments:

                if assessment.skill_name not in assessment_scores:

                    total_marks = assessment.total_marks or 100

                    assessment_scores[assessment.skill_name] = (
                        float(assessment.score or 0)
                        / float(total_marks)
                    ) * 100

            project_descriptions = [
                (
                    f"Project: {project['name']}. "
                    f"Description: {project['description']}. "
                    f"Technologies: {project['technologies']}"
                )
                for project in projects
            ]

            project_descriptions = list(
                dict.fromkeys(project_descriptions)
            )

            return {
                "learner_profile": profile,
                "claimed_skills": claimed_skills,
                "project_descriptions": project_descriptions,
                "assessment_scores": assessment_scores,
                "errors": []
            }

        finally:
            db.close()

    # =========================================
    # 2. SKILL DISCOVERY AGENT
    # =========================================

    def discover_skills(self, state):

        descriptions = state.get("project_descriptions", [])

        combined_description = "\n".join(descriptions)

        if combined_description.strip():

            discovery_results = self.discovery_agent.discover(
                combined_description
            )

        else:

            discovery_results = {
                "explicit_skills": [],
                "semantic_candidates": [],
                "total_explicit": 0,
                "total_candidates": 0
            }

        return {
            "discovery_results": discovery_results
        }

    # =========================================
    # 3. SKILL ANALYSIS + COMPETENCY AGENT
    # =========================================

    def evaluate_competencies(self, state):

        skill_analysis = self.skill_analyzer.analyze(
            discovery_results=state.get("discovery_results", {}),
            claimed_skills=state.get("claimed_skills", []),
            assessment_scores=state.get("assessment_scores", {})
        )

        competency_analysis = self.competency_agent.evaluate_skills(
            skills=skill_analysis.get("skills", []),
            assessment_scores=state.get("assessment_scores", {})
        )

        competency_analysis.update({
            "project_supported": skill_analysis.get(
                "project_supported", 0
            ),
            "claimed_skills": skill_analysis.get(
                "claimed_skills", 0
            ),
            "verified_skills": skill_analysis.get(
                "verified_skills", 0
            )
        })

        return {
            "competency_analysis": competency_analysis
        }

    # =========================================
    # 4. CAREER MATCHING AGENT
    # =========================================

    def match_careers(self, state):

        skills = state.get(
            "competency_analysis", {}
        ).get("skills", [])

        target_career = state.get(
            "learner_profile", {}
        ).get("target_career")

        career_analysis = self.career_agent.analyze(
            learner_skills=skills,
            target_career=target_career
        )

        return {
            "career_analysis": career_analysis
        }

    # =========================================
    # 5. PERFORMANCE ANALYSIS AGENT
    # =========================================

        # =========================================
    # 5. PERFORMANCE ANALYSIS AGENT
    # =========================================

    def analyze_performance(self, state):

        performance_analysis = self.performance_agent.analyze_learner(
            state["learner_id"]
        )

        deep_learning_analysis = performance_analysis.get(
            "deep_learning", {}
        )

        return {
            "performance_analysis": performance_analysis,
            "deep_learning_analysis": deep_learning_analysis
        }
    # =========================================
    # 6. LEARNING DEPENDENCY AGENT
    # =========================================

    def create_learning_path(self, state):

        profile = state.get("learner_profile", {})

        career_analysis = state.get("career_analysis", {})

        target_career = profile.get("target_career")

        target_analysis = career_analysis.get("target_career")

        if not target_analysis:

            top_career = career_analysis.get("top_career")

            if top_career:
                target_career = top_career["career"]

        if not target_career:

            return {
                "learning_path": {},
                "errors": state.get("errors", [])
                + ["No suitable target career was identified."]
            }

        existing_skills = [
            item["skill"]
            for item in state.get(
                "competency_analysis", {}
            ).get("skills", [])
        ]

        learning_path = self.dependency_agent.create_learning_path(
            career=target_career,
            existing_skills=existing_skills
        )

        return {
            "learning_path": learning_path
        }

    # =========================================
    # 7. ADAPTIVE LEARNING AGENT
    # =========================================

    def adaptive_learning(self, state):

        adaptive_analysis = self.adaptive_engine.generate_recommendations(
            competency_analysis=state.get(
                "competency_analysis", {}
            ),
            performance_analysis=state.get(
                "performance_analysis", {}
            ),
            learning_path=state.get(
                "learning_path", {}
            )
        )

        return {
            "adaptive_analysis": adaptive_analysis
        }

    # =========================================
    # CONDITIONAL LEARNING GENERATION
    # =========================================

    def should_generate_learning(self, state):

        if not state.get("generate_learning_content", False):
            return "skip"

        learning_path = state.get("learning_path", {})

        missing_skills = learning_path.get(
            "recommended_order", []
        )

        if missing_skills:
            return "generate"

        return "skip"

    # =========================================
    # 8. LEARNING AGENT - RAG + GEMINI
    # =========================================

    def generate_learning(self, state):

        learning_path = state.get("learning_path", {})

        recommended_order = learning_path.get(
            "recommended_order", []
        )

        if not recommended_order:

            return {
                "learning_content": {}
            }

        skill = recommended_order[0]

        profile = state.get("learner_profile", {})

        result = self.learning_agent.teach(
            skill=skill,
            target_career=learning_path.get("career"),
            experience_level=profile.get(
                "experience_level", "Beginner"
            )
        )

        return {
            "learning_content": result
        }

    # =========================================
    # 9. GEMINI-POWERED AI MENTOR AGENT
    # =========================================

    def mentor_guidance(self, state):

        mentor_guidance = self.mentor_agent.generate_guidance(
            learner_profile=state.get("learner_profile", {}),

            competency_analysis=state.get(
                "competency_analysis", {}
            ),

            career_analysis=state.get(
                "career_analysis", {}
            ),

            performance_analysis=state.get(
                "performance_analysis", {}
            ),

            learning_path=state.get(
                "learning_path", {}
            ),

            adaptive_analysis=state.get(
                "adaptive_analysis", {}
            )
        )

        return {
            "mentor_guidance": mentor_guidance
        }

    # =========================================
    # 10. FINAL RECOMMENDATIONS
    # =========================================

    def finalize(self, state):

        recommendations = []

        # Adaptive recommendations
        adaptive_analysis = state.get("adaptive_analysis", {})

        for item in adaptive_analysis.get("recommendations", []):

            skill = item.get("skill", "Unknown")
            strategy = item.get(
                "strategy", "assessment_required"
            )
            priority = item.get("priority", "Medium")

            recommendations.append(
                f"{skill}: {strategy.replace('_', ' ').title()} "
                f"(Priority: {priority})"
            )

        # Performance recommendations
        performance = state.get("performance_analysis", {})

        for item in performance.get("skill_insights", []):

            if item.get("latest_score", 0) < 50:

                recommendations.append(
                    f"Improve {item['skill']}: "
                    "assessment performance needs attention."
                )

        # Competency recommendations
        competency = state.get("competency_analysis", {})

        if competency.get("requires_assessment", 0) > 0:

            recommendations.append(
                "Complete SkillProof assessments to verify "
                "your unverified skills."
            )

        # Learning path recommendations
        learning_path = state.get("learning_path", {})

        for skill in learning_path.get("recommended_order", []):

            recommendations.append(
                f"Learn {skill} according to your career roadmap."
            )

        # Gemini Mentor result
        mentor = state.get("mentor_guidance", {})

        if mentor.get("success"):

            recommendations.append(
                "Your personalized Gemini AI Mentor report is ready."
            )

        # RAG learning result
        learning_content = state.get("learning_content", {})

        if learning_content.get("success"):

            recommendations.append(
                "Your personalized AI learning lesson is ready."
            )

        return {
            "final_recommendations": recommendations
        }

        # =========================================
    # RUN COMPLETE MULTI-AGENT WORKFLOW
    # =========================================

    def run(
        self,
        learner_id,
        generate_learning_content=False
    ):

        initial_state = {
            "learner_id": learner_id,
            "generate_learning_content": generate_learning_content,
            "errors": []
        }

        return self.graph.invoke(initial_state)

    # =========================================
    # RETRY AI MENTOR WITHOUT RERUNNING GRAPH
    # =========================================

    def regenerate_mentor_guidance(self, state):

        return self.mentor_agent.generate_guidance(
            learner_profile=state.get("learner_profile", {}),

            competency_analysis=state.get(
                "competency_analysis", {}
            ),

            career_analysis=state.get(
                "career_analysis", {}
            ),

            performance_analysis=state.get(
                "performance_analysis", {}
            ),

            learning_path=state.get(
                "learning_path", {}
            ),

            adaptive_analysis=state.get(
                "adaptive_analysis", {}
            )
        )