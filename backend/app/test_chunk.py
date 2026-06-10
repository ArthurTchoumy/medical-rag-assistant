from rag.loader import load_pdf
from rag.chunker import split_documents

docs = load_pdf(
    "data/raw/Tuberculose 2025_FR.pdf"
)

chunks = split_documents(docs)

print(f"Nombre de chunks : {len(chunks)}")

print("\nPremier chunk :\n")
print(chunks[0].page_content[:500])