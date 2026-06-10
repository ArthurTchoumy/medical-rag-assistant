# rag/retriever.py

from rag.embedder import embed_query
from rag.indexer import collection

def retrieve_context(question, k=5):

    query_embedding = embed_query(question)

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=k
    )

    return results["documents"][0]