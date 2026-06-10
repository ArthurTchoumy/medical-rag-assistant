# rag/rag_pipeline.py

from rag.retriever import retrieve_context
from rag.generator import generate_answer

def ask(question):

    contexts = retrieve_context(question)

    context_text = "\n\n".join(contexts)

    prompt = f"""
Tu es un assistant médical.

Réponds uniquement à partir du contexte fourni.

CONTEXTE :

{context_text}

QUESTION :

{question}

RÉPONSE :
"""

    return generate_answer(prompt)