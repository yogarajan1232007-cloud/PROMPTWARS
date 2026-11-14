from agents.mentor_agent import MentorAgent


def main():

    print("\nINITIALIZING SKILLMIND AI MENTOR...")

    mentor = MentorAgent()

    learner_profile = {
        "name": "Test Learner",
        "target_career": "Full Stack Developer",
        "experience_level": "Beginner",
        "education": "BCA"
    }

    competency_analysis = {
        "requires_assessment": 3,
        "skills": [
            {
                "skill": "React",
                "assessment_score": 33.33,
                "competency_level": "Beginner"
            },
            {
                "skill": "Python",
                "assessment_score": None,
                "competency_level": "Not Evaluated"
            }
        ]
    }

    career_analysis = {
        "target_career": {
            "career": "Full Stack Developer",
            "compatibility": 9.49
        }
    }

    performance_analysis = {
        "skill_insights": [
            {
                "skill": "React",
                "latest_score": 33.33,
                "recommendation": "Needs More Practice"
            }
        ]
    }

    learning_path = {
        "career": "Full Stack Developer",
        "missing_skills": [
            "HTML",
            "CSS",
            "Node.js",
            "Git"
        ],
        "recommended_order": [
            "HTML",
            "Git",
            "CSS",
            "Node.js"
        ]
    }

    adaptive_analysis = {
        "recommendations": [
            {
                "skill": "React",
                "strategy": "remedial_learning",
                "priority": "Critical"
            },
            {
                "skill": "Python",
                "strategy": "assessment_required",
                "priority": "High"
            }
        ]
    }

    print("\nGENERATING PERSONALIZED GUIDANCE...\n")

    result = mentor.generate_guidance(
        learner_profile=learner_profile,
        competency_analysis=competency_analysis,
        career_analysis=career_analysis,
        performance_analysis=performance_analysis,
        learning_path=learning_path,
        adaptive_analysis=adaptive_analysis
    )

    if result["success"]:

        print("=" * 60)
        print("SKILLMIND AI - GEMINI MENTOR")
        print("=" * 60)

        print("\nLEARNER:", result["learner"])

        print("\nTARGET CAREER:", result["target_career"])

        print("\nPERSONALIZED GUIDANCE:\n")

        print(result["guidance"])

        print("\nSOURCES:")

        for source in result["sources"]:
            print("-", source)

    else:

        print("\nMENTOR ERROR:")
        print(result["error"])


if __name__ == "__main__":
    main()