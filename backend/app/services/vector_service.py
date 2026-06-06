import uuid
from sentence_transformers import SentenceTransformer
from app.services.chroma_service import (
    collection
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def _normalize_text(value):
    if value is None:
        return ""
    return str(value).strip()


def _cosine_similarity(first, second):
    if first is None or second is None:
        return None

    dot_product = sum(a * b for a, b in zip(first, second))
    first_norm = sum(a * a for a in first) ** 0.5
    second_norm = sum(b * b for b in second) ** 0.5

    if first_norm == 0 or second_norm == 0:
        return None

    return dot_product / (first_norm * second_norm)


def _build_resume_chunks(resume_data):
    chunks = []

    for skill in resume_data.get("skills", []) or []:
        text = _normalize_text(skill)
        if text:
            chunks.append({
                "text": text,
                "type": "skill",
                "source": "skills"
            })

    for experience in resume_data.get("experience", []) or []:
        text = _normalize_text(experience)
        if text:
            chunks.append({
                "text": text,
                "type": "experience",
                "source": "experience"
            })

    for project in resume_data.get("projects", []) or []:
        text = _normalize_text(project)
        if text:
            chunks.append({
                "text": text,
                "type": "project",
                "source": "projects"
            })

    for certification in resume_data.get("certifications", []) or []:
        text = _normalize_text(certification)
        if text:
            chunks.append({
                "text": text,
                "type": "certification",
                "source": "certifications"
            })

    return chunks


def store_resume_vectors(resume_data):
    chunks = _build_resume_chunks(resume_data)
    if not chunks:
        return

    ids = []
    documents = []
    embeddings = []
    metadatas = []

    for chunk in chunks:
        ids.append(str(uuid.uuid4()))
        documents.append(chunk["text"])
        embeddings.append(model.encode(chunk["text"]).tolist())
        metadatas.append({
            "type": chunk["type"],
            "source": chunk["source"]
        })

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )


def search_resume_chunks(query, n_results=5):
    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        include=["documents", "metadatas", "embeddings", "distances"]
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    embeddings = results.get("embeddings", [[]])[0]
    distances = results.get("distances", [[]])[0]

    hits = []
    for idx, document in enumerate(documents):
        metadata = metadatas[idx] if idx < len(metadatas) else {}
        embedding = embeddings[idx] if idx < len(embeddings) else None
        distance = distances[idx] if idx < len(distances) else None
        similarity = _cosine_similarity(query_embedding, embedding)

        hits.append({
            "document": document,
            "metadata": metadata,
            "distance": distance,
            "similarity": similarity
        })

    return hits
