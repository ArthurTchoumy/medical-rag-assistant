from rag.loader import load_pdf

docs = load_pdf(
    "data/raw/Tuberculose 2025_FR.pdf"
)

print(len(docs))