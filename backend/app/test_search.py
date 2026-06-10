from rag.embedder import model
from rag.indexer import collection

query = "Quels sont les symptômes de la tuberculose ?"

query_embedding = model.encode([query])

results = collection.query(
    query_embeddings=query_embedding.tolist(),
    n_results=3
)

print("Nombre de résultats :")
print(len(results["documents"][0]))

print("\nPremier résultat :\n")

print(results["documents"][0][0][:1000])