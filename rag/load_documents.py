
from pathlib import Path
import sqlite3
import json
import numpy as np
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Find project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Read document
file_path = BASE_DIR / "docs" / "career_guide.txt"

with open(file_path, "r", encoding="utf-8") as file:
    text = file.read()

print("Document loaded successfully!")

# Create text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

# Split document
chunks = splitter.split_text(text)

print("\nTotal chunks:", len(chunks))

# Display chunks
for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i + 1} ---")
    print(chunk)

from langchain_ollama import OllamaEmbeddings

# Create embedding model
embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Convert first chunk into an embedding
# Convert all chunks into embeddings
embeddings = embedding_model.embed_documents(chunks)

print("\nAll embeddings created successfully!")
print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))
print("Embedding length:", len(embeddings[0]))

# Create database folder
db_path = BASE_DIR / "data" / "careerpilot.db"

# Connect to SQLite database
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS career_chunks (
    id INTEGER PRIMARY KEY,
    content TEXT,
    embedding TEXT
)
""")

# Store chunks and embeddings
for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
    cursor.execute(
        "INSERT OR REPLACE INTO career_chunks VALUES (?, ?, ?)",
        (i, chunk, json.dumps(embedding))
    )

connection.commit()
connection.close()

print("\nDocuments stored in SQLite successfully!")