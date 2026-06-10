# test_rag.py

from rag.rag_pipeline import ask

question = (
    "Quels sont les symptômes de la tuberculose ?"
)

response = ask(question)

print(response)