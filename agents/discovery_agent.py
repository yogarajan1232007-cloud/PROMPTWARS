import json
import re

from pathlib import Path
from intelligence.onnx_embeddings import SkillEmbeddingEngine


class DiscoveryAgent:

    def __init__(self):

        self.engine = SkillEmbeddingEngine()

        data_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "career_skills.json"
        )

        with open(data_path, "r", encoding="utf-8") as file:
            self.career_data = json.load(file)

        # =========================================
        # SKILL ALIASES
        # =========================================

        self.skill_aliases = {

            "HTML": ["html", "html5"],

            "CSS": ["css", "css3"],

            "JavaScript": ["javascript", "js"],

            "React": ["react.js", "reactjs", "react"],

            "Python": ["python"],

            "Node.js": ["node.js", "nodejs"],

            "Express.js": ["express.js", "expressjs"],

            "REST API": [
                "rest api",
                "restful api",
                "rest apis",
                "restful apis"
            ],

            "SQL": ["sql"],

            "MySQL": ["mysql"],

            "MongoDB": ["mongodb"],

            "Authentication": [
                "authentication",
                "user authentication",
                "login authentication"
            ],

            "Git": ["github", "git"],

            "Machine Learning": [
                "machine learning",
                "ml model"
            ],

            "Deep Learning": [
                "deep learning",
                "neural network"
            ],

            "TensorFlow": ["tensorflow"],

            "PyTorch": ["pytorch"],

            "RAG": [
                "retrieval augmented generation",
                "rag"
            ],

            "LLM": [
                "large language model",
                "llm"
            ],

            "Pandas": ["pandas"],

            "NumPy": ["numpy"],

            "Scikit-learn": [
                "scikit-learn",
                "sklearn"
            ],

            "Statistics": ["statistics"],

            "Data Visualization": [
                "data visualization",
                "data visualisation"
            ],

            "FastAPI": [
                "fastapi",
                "fast api"
            ],

            "SQLite": [
                "sqlite3",
                "sqlite"
            ]
        }

        # =========================================
        # SKILL DESCRIPTIONS FOR SEMANTIC DISCOVERY
        # =========================================

        self.skill_descriptions = {

            "HTML": "Creating webpage structures using HTML",

            "CSS": "Styling webpages and creating responsive layouts",

            "JavaScript": "Programming interactive web applications",

            "React": "Building frontend applications using React components",

            "Python": "Developing software using Python programming",

            "Node.js": "Building server side applications using Node.js",

            "Express.js": "Developing backend APIs using Express",

            "REST API": "Designing and integrating RESTful APIs",

            "SQL": "Querying and managing relational databases",

            "MySQL": "Managing relational databases using MySQL",

            "MongoDB": "Managing NoSQL document databases",

            "Authentication": "Implementing secure user authentication",

            "Git": "Managing source code with version control",

            "Machine Learning": "Developing predictive machine learning models",

            "Deep Learning": "Developing artificial neural networks",

            "TensorFlow": "Building machine learning models using TensorFlow",

            "PyTorch": "Developing deep learning models using PyTorch",

            "RAG": "Building retrieval augmented generation systems",

            "LLM": "Working with large language models",

            "Pandas": "Manipulating and analysing structured datasets",

            "NumPy": "Performing numerical computing using Python",

            "Scikit-learn": "Building machine learning models using Scikit-learn",

            "Statistics": "Applying statistical analysis",

            "Data Visualization": "Visualizing analytical data",

            "FastAPI": "Building backend APIs using the FastAPI Python framework",

            "SQLite": "Managing relational databases using SQLite"
        }

    # =========================================
    # EXPLICIT SKILL MATCHING
    # =========================================

    def _match_alias(self, text, alias):

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(alias)
            + r"(?![a-z0-9])"
        )

        return re.search(pattern, text) is not None

    # =========================================
    # DISCOVER SKILLS
    # =========================================

    def discover(self, project_description, threshold=0.55):

        if not isinstance(project_description, str):
            raise ValueError("Project description must be text.")

        if not project_description.strip():
            return {
                "explicit_skills": [],
                "semantic_candidates": [],
                "total_explicit": 0,
                "total_candidates": 0
            }

        text = project_description.lower()

        explicit_skills = []
        semantic_candidates = []

        # =========================================
        # 1. EXPLICIT SKILL EXTRACTION
        # =========================================

        for skill, aliases in self.skill_aliases.items():

            matched_alias = next(
                (
                    alias
                    for alias in aliases
                    if self._match_alias(text, alias)
                ),
                None
            )

            if matched_alias:

                explicit_skills.append({
                    "skill": skill,
                    "evidence_type": "Explicit Evidence",
                    "matched_text": matched_alias,
                    "status": "Mentioned in project"
                })

        # =========================================
        # 2. SEMANTIC SKILL DISCOVERY
        # =========================================

        descriptions = list(self.skill_descriptions.values())

        skills = list(self.skill_descriptions.keys())

        scores = self.engine.compare(
            project_description,
            descriptions
        )

        explicit_names = {
            item["skill"]
            for item in explicit_skills
        }

        for skill, score in zip(skills, scores):

            if skill in explicit_names:
                continue

            if score >= threshold:

                semantic_candidates.append({

                    "skill": skill,

                    "confidence": round(float(score), 3),

                    "evidence_type": "Semantic Candidate",

                    "status": "Requires verification"
                })

        semantic_candidates.sort(
            key=lambda item: item["confidence"],
            reverse=True
        )

        # =========================================
        # 3. RETURN DISCOVERY RESULTS
        # =========================================

        return {

            "explicit_skills": explicit_skills,

            "semantic_candidates": semantic_candidates,

            "total_explicit": len(explicit_skills),

            "total_candidates": len(semantic_candidates)
        }
