
from pathlib import Path
import sqlite3
import json
import numpy as np

from langchain_ollama import OllamaEmbeddings, ChatOllama

# Find project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Connect to SQLite database
db_path = BASE_DIR / "data" / "careerpilot.db"
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# Load embedding model
embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load LLM
llm = ChatOllama(
    model="qwen2.5-coder:1.5b",
    temperature=0
)

# Ask a question
query = input("Ask your career question: ")

# Convert question into embedding
query_embedding = np.array(
    embedding_model.embed_query(query)
)

# Retrieve stored chunks
cursor.execute("SELECT content, embedding FROM career_chunks")
results = cursor.fetchall()

# Calculate similarity
similarities = []

for content, embedding in results:
    stored_embedding = np.array(json.loads(embedding))

    similarity = np.dot(query_embedding, stored_embedding) / (
        np.linalg.norm(query_embedding) *
        np.linalg.norm(stored_embedding)
    )

    similarities.append((similarity, content))

connection.close()

# Get top 2 relevant chunks
similarities.sort(reverse=True, key=lambda x: x[0])

context = "\n\n".join(
    content for score, content in similarities[:2]
)

# Create prompt
prompt = f"""
You are CareerPilot AI, a helpful career guidance assistant.

Answer the question using only the information provided below.

If the answer is not available in the context, say:
"I don't have that information in my career guide."

Context:
{context}

Question:
{query}

Answer:
"""

# Generate answer
response = llm.invoke(prompt)

print("\nCareerPilot AI Answer:\n")
print(response.content)
