import streamlit as st
import plotly.graph_objects as go
import networkx as nx
from agents.learning_agent import LearningAgent
from agents.dependency_agent import DependencyAgent


st.set_page_config(
    page_title="Learning Roadmap | SKILLMIND",
    page_icon="🗺️",
    layout="wide"
)
@st.cache_resource
def get_learning_agent():
    return LearningAgent()

# ==========================================
# PAGE HEADER
# ==========================================

st.title("🗺️ Intelligent Learning Roadmap")

st.caption(
    "A personalized learning journey powered by "
    "AI intelligence and skill dependency graphs."
)

st.divider()


# ==========================================
# INPUT SECTION
# ==========================================

career_options = [
    "Full Stack Developer",
    "AI Engineer",
    "Data Scientist"
]

career = st.selectbox(
    "Select Target Career",
    career_options
)

skill_options = [
    "HTML",
    "CSS",
    "JavaScript",
    "Git",
    "React",
    "Python",
    "Node.js",
    "Express.js",
    "REST API",
    "SQL",
    "MySQL",
    "Authentication",
    "Statistics",
    "NumPy",
    "Pandas",
    "Machine Learning",
    "Deep Learning",
    "PyTorch",
    "LLM",
    "RAG",
    "Scikit-learn",
    "Data Visualization"
]

existing_skills = st.multiselect(
    "Select skills you already know",
    skill_options
)


# ==========================================
# GENERATE ROADMAP
# ==========================================

if st.button(
    "Generate Adaptive Roadmap",
    width="stretch"
):

    try:

        agent = DependencyAgent()

        roadmap = agent.create_learning_path(
            career,
            existing_skills
        )

        st.session_state["roadmap"] = roadmap

        st.session_state["roadmap_career"] = career

        st.success("Your learning roadmap is ready!")

    except Exception as error:

        st.error(f"Roadmap generation failed: {error}")


# ==========================================
# DISPLAY ROADMAP
# ==========================================

if (
    "roadmap" in st.session_state
    and st.session_state.get("roadmap_career") == career
):

    roadmap = st.session_state["roadmap"]

    agent = DependencyAgent()

    graph = agent.engine.build_graph(
        roadmap["career"]
    )

    known_skills = set(roadmap["known_skills"])

    st.divider()

    # ======================================
    # METRICS
    # ======================================

    st.subheader("Your Career Progress")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Known Skills",
        len(roadmap["known_skills"])
    )

    col2.metric(
        "Missing Skills",
        len(roadmap["missing_skills"])
    )

    col3.metric(
        "Career Skill Coverage",
        f"{roadmap['completion_percentage']}%"
    )

    st.progress(
        roadmap["completion_percentage"] / 100
    )

    st.divider()

    # ======================================
    # LEARNING SEQUENCE
    # ======================================

    st.subheader("📚 Your Learning Sequence")

    for index, skill in enumerate(
        roadmap["recommended_order"],
        start=1
    ):

        st.info(
            f"Phase {index}: {skill}"
        )

    st.divider()

    # ======================================
    # HIERARCHICAL SKILL GRAPH
    # ======================================

    st.subheader("🗺️ Your Interactive Skill Map")

    st.caption(
        "Follow the arrows to understand which skills "
        "you should learn first."
    )

    # Generate hierarchical levels
    levels = list(
        nx.topological_generations(graph)
    )

    positions = {}

    for level_index, nodes in enumerate(levels):

        count = len(nodes)

        for node_index, node in enumerate(nodes):

            positions[node] = (
                level_index,
                (count - 1) / 2 - node_index
            )

    # Create directional arrows
    annotations = []

    for source, target in graph.edges():

        x0, y0 = positions[source]

        x1, y1 = positions[target]

        annotations.append({

            "x": x1,
            "y": y1,

            "ax": x0,
            "ay": y0,

            "xref": "x",
            "yref": "y",

            "axref": "x",
            "ayref": "y",

            "showarrow": True,

            "arrowhead": 3,

            "arrowsize": 1.5,

            "arrowwidth": 2,

            "standoff": 20,
            "startstandoff": 20

        })

    # Create nodes
    node_x = []
    node_y = []
    node_text = []
    node_colors = []
    hover_text = []

    for node in graph.nodes():

        x, y = positions[node]

        node_x.append(x)
        node_y.append(y)

        if node == "Full Stack Project":

            color = "#A78BFA"
            label = "🏆 Final Project"

        elif node in known_skills:

            color = "#22C55E"
            label = "✓ " + node

        else:

            color = "#38BDF8"
            label = "📘 " + node

        node_colors.append(color)
        node_text.append(label)

        hover_text.append(
            f"Skill: {node}<br>"
            f"Status: {'Already Know' if node in known_skills else 'To Learn'}"
        )

    # Plotly graph
    node_trace = go.Scatter(

        x=node_x,
        y=node_y,

        mode="markers+text",

        text=node_text,

        textposition="bottom center",

        textfont=dict(size=13),

        marker=dict(

            size=32,

            color=node_colors,

            line=dict(
                width=2,
                color="white"
            )

        ),

        hovertext=hover_text,

        hoverinfo="text"

    )

    fig = go.Figure(
        data=[node_trace]
    )

    fig.update_layout(

        title="Your Journey Towards Your Dream Career",

        annotations=annotations,

        template="plotly_dark",

        height=850,

        showlegend=False,

        xaxis=dict(
            visible=False,
            showgrid=False,
            zeroline=False
        ),

        yaxis=dict(
            visible=False,
            showgrid=False,
            zeroline=False
        ),

        margin=dict(
            l=50,
            r=50,
            t=100,
            b=100
        )

    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    # ======================================
    # LEGEND
    # ======================================

    st.subheader("Understanding Your Skill Map")

    col1, col2, col3 = st.columns(3)

    col1.success("🟢 Already Know")

    col2.info("🔵 To Learn")

    col3.markdown("🏆 Final Project")


else:

    st.info(
        "Select your target career and existing skills, "
        "then generate your personalized roadmap."
    )
# ==========================================
# AI PERSONALIZED LEARNING
# ==========================================

if (
    "roadmap" in st.session_state
    and st.session_state.get("roadmap_career") == career
):

    roadmap = st.session_state["roadmap"]

    st.divider()

    st.header("🤖 AI Personalized Learning")

    st.caption(
        "Learn missing skills with personalized lessons "
        "powered by RAG and Gemini."
    )

    missing_skills = roadmap["missing_skills"]

    if missing_skills:

        selected_skill = st.selectbox(
            "Choose a skill you want to learn",
            missing_skills,
            key="ai_learning_skill"
        )

        learner_level = st.selectbox(
            "Your experience level",
            ["Beginner", "Intermediate", "Advanced"],
            key="ai_learning_level"
        )

        learner_question = st.text_area(
            "What do you want to understand?",
            value=(
                f"Teach me {selected_skill} with "
                "examples and practical exercises."
            ),
            key="ai_learning_question"
        )

        if st.button(
            "🚀 Generate AI Lesson",
            type="primary",
            key="generate_ai_lesson"
        ):

            try:

                with st.spinner(
                    "Retrieving knowledge and generating your lesson..."
                ):

                    learning_agent = get_learning_agent()

                    result = learning_agent.teach(
                        skill=selected_skill,
                        question=learner_question,
                        target_career=career,
                        experience_level=learner_level
                    )

                    st.session_state["ai_lesson_result"] = result

                if result["success"]:
                    st.success("Your personalized lesson is ready!")
                else:
                    st.warning(result["answer"])

            except Exception as error:

                st.error(f"Lesson generation failed: {error}")

        # Display lesson

        lesson = st.session_state.get("ai_lesson_result")

        if lesson and lesson["skill"] == selected_skill:

            st.divider()

            st.subheader(
                f"📚 Your {selected_skill} Learning Lesson"
            )

            if lesson["success"]:

                st.markdown(lesson["answer"])

                st.subheader("📖 Learning Sources")

                for source in lesson["sources"]:
                    st.write(f"• {source}")

    else:

        st.success(
            "You have evidence for all skills in this roadmap!"
        )

else:

    st.info(
        "Generate your adaptive roadmap first to access "
        "AI Personalized Learning."
    )