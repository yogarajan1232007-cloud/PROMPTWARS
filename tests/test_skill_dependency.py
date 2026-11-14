from intelligence.skill_dependency_graph import (
    SkillDependencyEngine
)


def test_full_stack_dependencies():

    engine = SkillDependencyEngine()

    result = engine.analyze_skills(

        "Full Stack Developer",

        ["HTML", "CSS", "JavaScript"]
    )

    order = result["learning_order"]

    assert order.index("React") < order.index(
        "Full Stack Project"
    )

    assert order.index("Node.js") < order.index(
        "Express.js"
    )

    assert "HTML" not in order


def test_dependency_graph_is_valid():

    engine = SkillDependencyEngine()

    graph = engine.build_graph(
        "Full Stack Developer"
    )

    import networkx as nx

    assert nx.is_directed_acyclic_graph(graph)


def test_all_skills_known():

    engine = SkillDependencyEngine()

    graph = engine.build_graph(
        "Full Stack Developer"
    )

    result = engine.analyze_skills(

        "Full Stack Developer",

        list(graph.nodes)
    )

    assert result["missing_skills"] == []