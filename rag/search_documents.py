
from pathlib import Path
import sqlite3
import json
import numpy as np

from langchain_ollama import OllamaEmbeddings

# Find project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Connect to database
db_path = BASE_DIR / "data" / "careerpilot.db"
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# Load embedding model
embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Ask user a question
query = input("Ask your career question: ")

# Convert question into embedding
query_embedding = embedding_model.embed_query(query)

# Get stored chunks
cursor.execute("SELECT content, embedding FROM career_chunks")
results = cursor.fetchall()

# Compare question with stored embeddings
similarities = []

for content, embedding in results:

    stored_embedding = np.array(json.loads(embedding))

    similarity = np.dot(query_embedding, stored_embedding) / (
        np.linalg.norm(query_embedding) *
        np.linalg.norm(stored_embedding)
    )

    similarities.append((similarity, content))

connection.close()

# Sort by similarity
similarities.sort(reverse=True, key=lambda x: x[0])

# Display top 2 results
print("\nRelevant information:\n")

for score, content in similarities[:2]:
    print(content)
    print("Similarity score:", round(float(score), 4))
    print("-" * 50)
