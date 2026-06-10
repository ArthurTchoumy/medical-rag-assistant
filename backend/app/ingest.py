from rag.loader import load_pdf
from rag.chunker import split_documents
from rag.embedder import embed_texts
from rag.indexer import index_chunks

print("Chargement PDF...")

docs = load_pdf(
    "data/raw/Tuberculose 2025_FR.pdf"
)

print(f"{len(docs)} pages chargées")

print("Découpage en chunks...")

chunks = split_documents(docs)

print(f"{len(chunks)} chunks créés")

texts = [
    chunk.page_content
    for chunk in chunks
]

print("Calcul des embeddings...")

embeddings = embed_texts(texts)

print("Indexation Chroma...")

index_chunks(
    chunks,
    embeddings
)

print("INDEXATION TERMINÉE")