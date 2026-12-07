
from fastapi import FastAPI
from backend.job_recommender import recommend_jobs
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
import sqlite3
import json
import numpy as np
from fastapi import UploadFile, File, HTTPException
from backend.resume_analyzer import extract_resume_text

from langchain_ollama import OllamaEmbeddings, ChatOllama
import pandas as pd
import joblib

# 1. Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

# 2. Load ML models
preprocessor = joblib.load(MODEL_DIR / "preprocessor.pkl")
model = joblib.load(MODEL_DIR / "random_forest.pkl")

# 3. Create FastAPI application
app = FastAPI(
    title="CareerPilot AI",
    description="AI-powered Student Placement Prediction API",
    version="1.0"
)

# 4. Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://careerpilot-ai-frontend-d76y.onrender.com/"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 5. Define student input
class StudentData(BaseModel):
    gender: str
    ssc_p: float
    ssc_b: str
    hsc_p: float
    hsc_b: str
    hsc_s: str
    degree_p: float
    degree_t: str
    workex: str
    etest_p: float
    specialisation: str
    mba_p: float

# 6. Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to CareerPilot AI API",
        "status": "Running"
    }

# 7. Prediction route
@app.post("/predict")
def predict_placement(student: StudentData):

    student_df = pd.DataFrame([student.model_dump()])

    processed_data = preprocessor.transform(student_df)

    prediction = model.predict(processed_data)[0]

    return {
        "student_name": "Student",
        "placement_prediction": str(prediction)
    }

# RAG models
embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

llm = ChatOllama(
    model="qwen2.5-coder:1.5b",
    temperature=0
)

@app.post("/ask")
def ask_career_question(question: str):

    db_path = BASE_DIR / "data" / "careerpilot.db"

    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    query_embedding = np.array(
        embedding_model.embed_query(question)
    )

    cursor.execute("SELECT content, embedding FROM career_chunks")
    results = cursor.fetchall()

    similarities = []

    for content, embedding in results:
        stored_embedding = np.array(json.loads(embedding))

        similarity = np.dot(query_embedding, stored_embedding) / (
            np.linalg.norm(query_embedding) *
            np.linalg.norm(stored_embedding)
        )

        similarities.append((similarity, content))

    connection.close()

    similarities.sort(reverse=True, key=lambda x: x[0])

    context = "\n\n".join(
        content for score, content in similarities[:2]
    )

    prompt = f"""
    Answer using only the following career guide information.

    Context:
    {context}

    Question:
    {question}
    """

    response = llm.invoke(prompt)

    return {"answer": response.content}

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file"
        )

    try:
        contents = await file.read()

        import io
        from pypdf import PdfReader

        reader = PdfReader(io.BytesIO(contents))

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )

        return {
            "filename": file.filename,
            "resume_text": text
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to read resume"
        )



@app.post("/analyze-resume")
async def analyze_resume(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file"
        )

    import io
    from pypdf import PdfReader

    contents = await file.read()
    reader = PdfReader(io.BytesIO(contents))

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    if not resume_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found"
        )

    prompt = f"""
    You are an expert career advisor.

    Analyze this student resume.

    Provide:
    1. Resume summary
    2. Technical skills identified
    3. Missing or recommended skills
    4. Resume strengths
    5. Areas for improvement
    6. Suggestions for AI/ML career preparation

    Resume:
    {resume_text}
    """

    response = llm.invoke(prompt)

    return {
        "filename": file.filename,
        "analysis": response.content
    }



from pydantic import BaseModel

class JobRequest(BaseModel):
    skills: str


@app.post("/recommend-jobs")
def get_job_recommendations(data: JobRequest):

    if not data.skills.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter your skills"
        )

    recommendations = recommend_jobs(data.skills, llm)

    return {
        "recommendations": recommendations
    }

