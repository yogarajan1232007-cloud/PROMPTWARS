from pprint import pprint

from agents.orchestrator import SkillMindOrchestrator


def main():

    print("\nINITIALIZING SKILLMIND AI ORCHESTRATOR...")

    orchestrator = SkillMindOrchestrator()

    print("\nRUNNING MULTI-AGENT WORKFLOW...")

    result = orchestrator.run(
        learner_id=1,
        generate_learning_content=False
    )

    print("\n" + "=" * 60)
    print("SKILLMIND AI - MULTI-AGENT RESULTS")
    print("=" * 60)

    print("\n1. LEARNER PROFILE")
    pprint(result.get("learner_profile"))

    print("\n2. DISCOVERED SKILLS")
    pprint(result.get("discovery_results"))

    print("\n3. COMPETENCY ANALYSIS")
    pprint(result.get("competency_analysis"))

    print("\n4. CAREER ANALYSIS")
    pprint(result.get("career_analysis"))

    print("\n5. PERFORMANCE ANALYSIS")
    pprint(result.get("performance_analysis"))

    print("\n6. ADAPTIVE LEARNING PATH")
    pprint(result.get("learning_path"))

    print("\n7. MENTOR GUIDANCE")
    pprint(result.get("mentor_guidance"))

    print("\n8. FINAL RECOMMENDATIONS")
    pprint(result.get("final_recommendations"))

    print("\nWORKFLOW EXECUTION COMPLETED!")


if __name__ == "__main__":
    main()