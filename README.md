# CareerPilot-AI 🚀

An AI-powered career guidance and placement assistance platform built using Machine Learning, Generative AI, Retrieval-Augmented Generation (RAG), Ollama, FastAPI, and React.

## 🌟 Features

### 1. Placement Prediction
- Predicts student placement status using Machine Learning.
- Uses academic performance and other student details.
- Trained Logistic Regression and Random Forest models.

### 2. AI Career Assistant
- Answers career-related questions.
- Uses Retrieval-Augmented Generation (RAG).
- Retrieves relevant information from a career guidance knowledge base.
- Uses local Ollama models for embeddings and text generation.

### 3. AI Resume Analyzer
- Upload PDF resumes.
- Extracts resume text.
- Generates AI-powered feedback.
- Identifies strengths and improvement areas.

### 4. AI Job Recommendation
- Accepts student skills.
- Recommends suitable job roles.
- Suggests additional skills and projects.
- Provides a career improvement plan.

## 🛠️ Technologies Used

**Frontend**
- React.js
- Vite
- CSS

**Backend**
- Python
- FastAPI
- Uvicorn

**Machine Learning**
- Pandas
- NumPy
- Scikit-learn
- Joblib

**Generative AI**
- Ollama
- Qwen2.5-Coder
- Nomic Embed Text
- LangChain

**Database and RAG**
- SQLite
- Semantic Search
- Cosine Similarity
- Retrieval-Augmented Generation

## 📁 Project Structure

```text
CareerPilot-AI/
│
├── backend/
│   ├── main.py
│   ├── resume_analyzer.py
│   └── job_recommender.py
│
├── frontend/
│   └── src/
│       ├── App.jsx
│       ├── App.css
│       └── main.jsx
│
├── ml/
│   ├── dataset/
│   └── notebooks/
│
├── rag/
│   ├── load_documents.py
│   ├── search_documents.py
│   └── rag_pipeline.py
│
├── data/
│   └── careerpilot.db
│
├── docs/
│   └── career_guide.txt
│
├── models/
│   ├── preprocessor.pkl
│   └── random_forest.pkl
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd CareerPilot-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the required models:

```bash
ollama pull qwen2.5-coder:1.5b
ollama pull nomic-embed-text
```

### 5. Start the backend

From the project root:

```bash
python -m uvicorn backend.main:app --reload
```

Backend documentation:

http://127.0.0.1:8000/docs

### 6. Start the frontend

Open another terminal:

```bash
cd frontend
npm install
node ./node_modules/vite/bin/vite.js
```

Frontend:

http://localhost:5173/

## 🎯 Project Objective

The objective of CareerPilot-AI is to help students make better career decisions through machine learning predictions, AI-powered career guidance, resume feedback, and job recommendations.

## 🔮 Future Improvements

- Job portal integration
- User authentication
- Student dashboard
- Advanced resume scoring
- Interview preparation assistant
- Personalized learning roadmaps

## 👨‍💻 Author

Developed as an AI/ML portfolio project.
