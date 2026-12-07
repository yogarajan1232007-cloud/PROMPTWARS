# 🧠 SkillMind AI

### Autonomous Career Intelligence & Competency Evolution Platform

\<p align="center">   \<strong>Discover Your Skills. Validate Your Competencies. Engineer Your Career.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.14-blue?logo=python](https://img.shields.io/badge/Python-3.14-blue?logo=python)" alt="Python">   \<img src="[https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit)" alt="Streamlit">   \<img src="[https://img.shields.io/badge/AI-Gemini-4285F4?logo=google](https://img.shields.io/badge/AI-Gemini-4285F4?logo=google)" alt="Gemini">   \<img src="[https://img.shields.io/badge/Embeddings-ONNX_Runtime-purple](https://img.shields.io/badge/Embeddings-ONNX_Runtime-purple)" alt="ONNX">   \<img src="[https://img.shields.io/badge/Vector_Search-FAISS-green](https://img.shields.io/badge/Vector_Search-FAISS-green)" alt="FAISS">   \<img src="[https://img.shields.io/badge/Deployment-Render-46E3B7?logo=render](https://img.shields.io/badge/Deployment-Render-46E3B7?logo=render)" alt="Render"> \</p>

\<p align="center">   \<a href="[https://promptwars-c1jg.onrender.com/](https://promptwars-c1jg.onrender.com/)">     🚀 Live Application   \</a>   |   \<a href="[https://github.com/yogarajan1232007-cloud/PROMPTWARS](https://github.com/yogarajan1232007-cloud/PROMPTWARS)">     💻 GitHub Repository   \</a> \</p>

---

## 📌 Overview

**SkillMind AI** is an AI-powered career intelligence and personalized learning platform designed to help learners understand their existing capabilities, identify skill gaps, validate competencies, and develop personalized career pathways.

Traditional learning platforms primarily recommend courses based on user interests. SkillMind AI takes a more intelligent approach by combining AI agents, competency analysis, machine learning, semantic search, and Retrieval-Augmented Generation (RAG).

The platform analyzes learner information, identifies potential skills, evaluates competency levels, explores career opportunities, and generates adaptive learning roadmaps.

It also includes an AI Mentor chatbot that provides contextual learning guidance using a knowledge base and Gemini-powered responses.

### 🎯 Core Objectives

- Discover hidden skills from learner profiles, projects, and experience.
- Analyze and evaluate technical competencies.
- Identify missing skills required for career goals.
- Understand relationships and dependencies between skills.
- Generate personalized learning roadmaps.
- Validate practical knowledge through SkillProof assessments.
- Track learner progress and performance.
- Provide contextual AI-powered mentorship.

---

## 🌐 Live Application

**Try SkillMind AI:**

[https://promptwars-c1jg.onrender.com/](https://promptwars-c1jg.onrender.com/)

The application is deployed using Render.

---

## ✨ Key Features

### 1. 📊 Dashboard

A centralized overview of the learner's career development journey.

Features:

- Learner overview.
- Skill development insights.
- Career intelligence information.
- Learning progress indicators.
- Personalized platform navigation.

### 2. 👤 Learner Profile

Build and maintain a personalized learner profile.

Features:

- Learner information.
- Educational background.
- Technical skills.
- Projects and experience.
- Learning interests.
- Career preferences.

The learner profile provides the foundational information used by the platform's intelligence engines.

### 3. 🔍 Skill Intelligence

Discover and analyze a learner's technical capabilities.

Features:

- Skill discovery.
- Competency analysis.
- Skill gap identification.
- Skill relationship analysis.
- Technical capability insights.

The platform uses AI-powered analysis to understand the relationship between existing skills and potential career opportunities.

### 4. 💼 Career Explorer

Explore potential career pathways based on learner capabilities and interests.

Features:

- Career role exploration.
- Required skill analysis.
- Career compatibility insights.
- Skill gap identification.
- Career development recommendations.

### 5. 🗺️ Learning Roadmap

Generate personalized learning pathways based on career objectives and competency gaps.

Features:

- Personalized learning recommendations.
- Skill dependency awareness.
- Structured learning progression.
- Resource recommendations.
- Adaptive learning guidance.

The roadmap helps learners understand what to learn, why to learn it, and what to focus on next.

### 6. 🏆 SkillProof Arena

A competency validation environment designed to evaluate practical knowledge.

Features:

- Skill-based assessments.
- Knowledge validation.
- Assessment performance tracking.
- Competency evaluation.
- Skill improvement insights.

The objective is to move beyond simply listing skills and encourage learners to demonstrate their actual capabilities.

### 7. 📈 Progress Analytics

Monitor learning progress and competency development.

Features:

- Learning performance insights.
- Assessment results.
- Skill development tracking.
- Progress visualization.
- Performance-based recommendations.

### 8. 🤖 AI Mentor

An interactive AI-powered learning assistant.

Features:

- Conversational AI mentorship.
- Context-aware responses.
- Personalized learning guidance.
- Knowledge-base retrieval.
- RAG-powered answers.
- Relevant source references.

The AI Mentor combines Gemini with the platform's Retrieval-Augmented Generation pipeline to provide contextual responses.

---

## 🏗️ System Architecture

SkillMind AI follows a modular AI architecture that combines specialized intelligence agents with shared intelligence services.

```mermaid
flowchart TD
    A[Learner] --> B[Streamlit Application]

    B --> C[Learner Profile]
    C --> D[AI Agent Layer]

    D --> E[Discovery Agent]
    D --> F[Competency Agent]
    D --> G[Learning Agent]
    D --> H[Career Intelligence]
    D --> I[Mentor Agent]

    E --> J[Intelligence Engines]
    F --> J
    G --> J
    H --> J
    I --> J

    J --> K[ONNX Embedding Engine]
    J --> L[Skill Analysis]
    J --> M[Adaptive Intelligence]

    K --> N[FAISS Vector Store]
    N --> O[RAG Retriever]

    O --> P[Gemini AI]
    P --> Q[Personalized Recommendations]

    Q --> B
    B --> R[SQLite Database]
```

### Architecture Components

| Component            | Responsibility                                     |
| -------------------- | -------------------------------------------------- |
| Streamlit            | Application interface                              |
| AI Agents            | Specialized learning and career intelligence tasks |
| Intelligence Engines | Skill discovery, competency and adaptive analysis  |
| ONNX Runtime         | Efficient semantic embedding inference             |
| Tokenizers           | Lightweight text tokenization                      |
| FAISS                | Vector similarity search                           |
| RAG                  | Contextual knowledge retrieval                     |
| Gemini               | AI-powered reasoning and responses                 |
| SQLite               | Learner and application data storage               |

---

## 🧠 AI Intelligence Architecture

SkillMind AI combines multiple intelligence capabilities.

### 1. Discovery Intelligence

Identifies potential learner skills using profile information, projects, and experience.

### 2. Competency Intelligence

Analyzes the learner's existing capabilities and evaluates competency gaps.

### 3. Dependency Intelligence

Analyzes relationships between skills to support structured learning progression.

### 4. Adaptive Intelligence

Uses learner performance and assessment information to support personalized learning recommendations.

---

## 🤖 AI Agent Architecture

The application uses specialized AI agents to organize different intelligence responsibilities.

The platform includes agent-driven capabilities for:

- Skill discovery.
- Competency evaluation.
- Career analysis.
- Learning recommendations.
- Adaptive learning.
- AI mentorship.

The agents work with shared intelligence components, application data, and knowledge retrieval services.

---

## 🔎 Retrieval-Augmented Generation (RAG)

SkillMind AI implements a Retrieval-Augmented Generation architecture to provide knowledge-grounded AI responses.

Instead of depending exclusively on the language model's internal knowledge, the application retrieves relevant information from its local knowledge base.

### RAG Workflow

```mermaid
flowchart TD
    A[User Question] --> B[Text Processing]
    B --> C[ONNX Embedding Engine]
    C --> D[384-Dimensional Embedding]
    D --> E[FAISS Similarity Search]
    E --> F[Relevant Knowledge Retrieval]
    F --> G[Context Construction]
    G --> H[Gemini AI]
    H --> I[Contextual Response]
    I --> J[Display Response and Sources]
```

### RAG Components

| Technology       | Purpose                           |
| ---------------- | --------------------------------- |
| ONNX Runtime     | Executes the embedding model      |
| all-MiniLM-L6-v2 | Generates semantic embeddings     |
| Tokenizers       | Converts text into model inputs   |
| FAISS            | Performs vector similarity search |
| Knowledge Base   | Stores learning-related documents |
| Gemini           | Generates contextual responses    |

### Knowledge Base

The project maintains a local knowledge base containing learning-related information and supporting resources.

Important files include:

```text
data/
├── assessments.json
├── career_skills.json
├── learning_resources.json
├── skill_dependencies.json
├── knowledge/
│   └── fullstack_learning.txt
└── vector_store/
    ├── documents.json
    └── knowledge.faiss
```

The existing FAISS index and document collection are used by the retrieval pipeline.

---

## ⚡ ONNX-Based Embedding Optimization

One of the important engineering improvements in SkillMind AI is the migration from the original SentenceTransformers runtime to ONNX Runtime.

The original embedding implementation depended on heavyweight machine learning libraries.

To reduce deployment overhead, the embedding model was exported to ONNX format.

### Previous Architecture

```text
SentenceTransformers
        |
   Transformers
        |
      PyTorch
        |
   Embeddings
```

### Optimized Architecture

```text
Tokenizer
    |
ONNX Runtime
    |
ONNX Model
    |
384-Dimensional Embeddings
    |
FAISS
```

### Optimization Details

- Model: `all-MiniLM-L6-v2`
- Embedding dimensions: 384
- Maximum sequence length: 256
- Inference provider: ONNX Runtime CPU
- Tokenization: Lightweight Tokenizers library
- Vector search: FAISS CPU
- Shared model resources through caching.

### Model Directory

```text
models/
└── all-MiniLM-L6-v2-onnx/
    ├── model.onnx
    ├── tokenizer.json
    ├── tokenizer_config.json
    ├── special_tokens_map.json
    ├── vocab.txt
    └── config.json
```

### Optimization Validation

The ONNX implementation was compared with the original SentenceTransformer implementation.

Validation results:

- Embedding shape: `(8, 384)`
- Minimum cosine similarity: `1.0`
- Maximum absolute difference: approximately `1.34e-07`

This verified that the exported model preserved the original embedding behavior in the tested inputs.

The optimized implementation avoids loading PyTorch and SentenceTransformers in the production embedding pipeline.

---

## 🛠️ Technology Stack

### Programming Language

- Python

### Frontend

- Streamlit
- Custom CSS
- Plotly

### Artificial Intelligence

- Google Gemini
- Agent-based architecture
- Generative AI
- Retrieval-Augmented Generation

### Machine Learning

- ONNX Runtime
- Tokenizers
- Scikit-learn
- NumPy
- SciPy

### Vector Database

- FAISS CPU

### Data Management

- SQLite
- SQLAlchemy
- JSON

### Deployment

- Git
- GitHub
- Render

---

## 📁 Project Structure

```text
SKILLMIND-AI/
│
├── agents/
│   ├── discovery_agent.py
│   ├── learning_agent.py
│   ├── mentor_agent.py
│   └── ...
│
├── data/
│   ├── assessments.json
│   ├── career_skills.json
│   ├── learning_resources.json
│   ├── skill_dependencies.json
│   │
│   ├── knowledge/
│   │   └── fullstack_learning.txt
│   │
│   └── vector_store/
│       ├── documents.json
│       └── knowledge.faiss
│
├── database/
│   └── db.py
│
├── intelligence/
│   └── onnx_embeddings.py
│
├── models/
│   └── all-MiniLM-L6-v2-onnx/
│       ├── model.onnx
│       ├── tokenizer.json
│       └── ...
│
├── pages/
│   ├── 1_Dashboard.py
│   ├── 2_Learner_Profile.py
│   ├── 3_Skill_Intelligence.py
│   ├── 4_Career_Explorer.py
│   ├── 5_Learning_Roadmap.py
│   ├── 6_SkillProof_Arena.py
│   ├── 7_Progress_Analytics.py
│   └── 8_AI_Mentor.py
│
├── rag/
│   ├── retriever.py
│   ├── generator.py
│   ├── resources.py
│   └── vector_store.py
│
├── tests/
│
├── utils/
│
├── app.py
├── requirements.txt
├── requirements-deploy.txt
├── .gitignore
└── README.md
```

*Note: This is a logical overview of the main project components. Individual filenames may differ as the project evolves.*

---

## 🚀 Getting Started

Follow these instructions to run SkillMind AI locally.

### Prerequisites

Install the following:

- Python
- Git
- A Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/yogarajan1232007-cloud/PROMPTWARS.git
```

### 2. Navigate to the Project

```bash
cd PROMPTWARS
```

### 3. Create a Virtual Environment

Windows:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

For the complete development environment:

```bash
pip install -r requirements.txt
```

For the lightweight deployment environment:

```bash
pip install -r requirements-deploy.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root.

Add the following configuration:

```env
GEMINI_API_KEY=your_gemini_api_key

GEMINI_MODEL=your_primary_gemini_model

GEMINI_FALLBACK_MODEL=your_fallback_gemini_model
```

Replace the example values with your actual Gemini API credentials and configured model identifiers.

**Important:** Never upload your `.env` file or expose your API key in GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will normally open at:

```text
http://localhost:8501
```

---

## ☁️ Deployment on Render

SkillMind AI is deployed using Render.

### Production Configuration

| Setting           | Value                                                                                                                    |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Platform          | Render                                                                                                                   |
| Runtime           | Python                                                                                                                   |
| Build Command     | `pip install -r requirements-deploy.txt`                                                                                 |
| Start Command     | `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true --server.fileWatcherType none` |
| Embedding Runtime | ONNX Runtime                                                                                                             |
| Vector Search     | FAISS CPU                                                                                                                |

### Deployment Steps

1. Push the project to GitHub.
2. Create a new Web Service in Render.
3. Connect the GitHub repository.
4. Configure the build command:

```bash
pip install -r requirements-deploy.txt
```

5. Configure the start command:

```bash
streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true --server.fileWatcherType none
```

6. Add the required environment variables in Render.
7. Deploy the application.
8. Verify the deployment logs.
9. Open the generated application URL.

### Why a Separate Deployment Requirements File?

The project maintains two dependency files:

| File                      | Purpose                            |
| ------------------------- | ---------------------------------- |
| `requirements.txt`        | Full development environment       |
| `requirements-deploy.txt` | Lightweight production environment |

The deployment requirements avoid unnecessary PyTorch and CUDA dependencies because production embeddings use ONNX Runtime.

This reduces unnecessary installation overhead and helps optimize the deployment environment.

### Deployment Notes

- The ONNX model files must be present in the repository.
- The FAISS index and its corresponding document data must be available.
- Configure Gemini credentials through Render environment variables.
- Monitor application memory usage.
- Render free instances may sleep after inactivity.
- Local filesystem data on ephemeral instances should not be treated as permanent storage.

For persistent learner data in production, consider a managed database or an appropriately configured persistent storage solution.

---

## 🔐 Security Considerations

- Keep API keys in environment variables.
- Never commit `.env` files.
- Avoid exposing sensitive learner information.
- Validate user inputs.
- Protect database files and application secrets.
- Use secure configuration for production deployment.

---

## 🧪 Testing and Validation

The project includes testing and validation for important intelligence components.

Areas of validation include:

- ONNX embedding generation.
- Embedding equivalence checks.
- FAISS vector retrieval.
- RAG knowledge retrieval.
- Gemini response generation.
- Application module functionality.
- Production deployment startup.

The ONNX migration was validated against the original embedding implementation to verify numerical consistency.

---

## 🔮 Future Enhancements

Potential areas for further development include:

- Advanced learner performance prediction.
- More sophisticated adaptive learning algorithms.
- Expanded career intelligence datasets.
- Additional assessment types.
- Improved competency validation.
- More extensive knowledge-base coverage.
- Persistent production database infrastructure.
- Enhanced analytics and progress visualization.
- Further inference and memory optimization.

---

## 💡 Why SkillMind AI?

SkillMind AI aims to transform the way learners approach career development.

Instead of simply recommending courses, it connects multiple stages of the learning journey:

| Traditional Learning Approach  | SkillMind AI Approach                |
| ------------------------------ | ------------------------------------ |
| Static skill lists             | AI-powered skill discovery           |
| Generic recommendations        | Personalized learning pathways       |
| Self-reported competencies     | Skill validation through assessments |
| Independent learning resources | Knowledge-grounded AI guidance       |
| Basic progress tracking        | Competency-focused analytics         |
| Fixed learning plans           | Adaptive learning recommendations    |

The goal is to help learners make informed decisions about their skills, career direction, and continuous development.

---

## 👨‍💻 Author

**Yogarajan R**

GitHub: [@yogarajan1232007-cloud](https://github.com/yogarajan1232007-cloud)

Project Repository: [PROMPTWARS](https://github.com/yogarajan1232007-cloud/PROMPTWARS)

---

## 📜 License

A license has not yet been specified for this repository.

Unless a license is added, the project should be treated as proprietary and reuse or redistribution should not be assumed to be permitted.

---

\<p align="center">
&#x20; \<strong>🧠 SkillMind AI — Discover. Validate. Develop. Evolve.\</strong>
\</p>

\<p align="center">
&#x20; Built with AI, intelligent agents, ONNX Runtime, FAISS, RAG, and Gemini.
\</p>
