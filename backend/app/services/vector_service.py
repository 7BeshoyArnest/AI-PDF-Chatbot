
from pathlib import Path

import chromadb


# Store the database locally inside the backend folder
BASE_DIR = Path(__file__).resolve().parents[2]
DB_PATH = BASE_DIR / "data" / "chroma"

DB_PATH.mkdir(parents=True, exist_ok=True)


# Initialize ChromaDB
client = chromadb.PersistentClient(
    path=str(DB_PATH)
)


# Create or load the collection
collection = client.get_or_create_collection(
    name="pdf_knowledge",
    metadata={"hnsw:space": "cosine"}
)


def add_document_chunks(
    document_id: str,
    filename: str,
    chunks: list[str]
):
    ids = [
        f"{document_id}_{index}"
        for index in range(len(chunks))
    ]

    metadatas = [
        {
            "document_id": document_id,
            "filename": filename,
            "chunk_index": index
        }
        for index in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        metadatas=metadatas
    )




def search_relevant_chunks(
    query: str,
    n_results: int = 3,
    distance_threshold: float = 0.90
):
    empty_results = {
        "documents": [[]],
        "metadatas": [[]],
        "distances": [[]]
    }

    if collection.count() == 0:
        return empty_results

    results = collection.query(
        query_texts=[query],
        n_results=min(n_results, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    filtered_results = [
        (document, metadata, distance)
        for document, metadata, distance
        in zip(documents, metadatas, distances)
        if distance <= distance_threshold
    ]

    if not filtered_results:
        return empty_results

    return {
        "documents": [[item[0] for item in filtered_results]],
        "metadatas": [[item[1] for item in filtered_results]],
        "distances": [[item[2] for item in filtered_results]]
    }

