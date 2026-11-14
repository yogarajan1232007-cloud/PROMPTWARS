import json
import networkx as nx

from pathlib import Path


class SkillDependencyEngine:

    def __init__(self):

        self.data_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "skill_dependencies.json"
        )

        with open(self.data_path, "r", encoding="utf-8") as file:

            self.career_data = json.load(file)

    def build_graph(self, career):

        if career not in self.career_data:

            raise ValueError("Career not found.")

        data = self.career_data[career]

        graph = nx.DiGraph()

        graph.add_nodes_from(data["skills"])

        graph.add_edges_from(data["dependencies"])

        if not nx.is_directed_acyclic_graph(graph):

            raise ValueError(
                "Invalid dependency graph: circular dependency detected."
            )

        return graph

    def analyze_skills(self, career, existing_skills):

        graph = self.build_graph(career)

        normalized_existing = {
            skill.strip().lower()
            for skill in existing_skills
        }

        known_skills = {

            node for node in graph.nodes

            if node.lower() in normalized_existing
        }

        missing_skills = (
            set(graph.nodes) - known_skills
        )

        learning_order = list(
            nx.topological_sort(graph)
        )

        recommended_order = [

            skill for skill in learning_order

            if skill in missing_skills
        ]

        return {

            "career": career,

            "known_skills": sorted(known_skills),

            "missing_skills": sorted(missing_skills),

            "learning_order": recommended_order,

            "total_required": len(graph.nodes),

            "total_known": len(known_skills),

            "graph": graph
        }