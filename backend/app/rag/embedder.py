from sentence_transformers import SentenceTransformer

MODEL_NAME = (
    "pritamdeka/BioBERT-mnli-snli-scinli-scitail-mednli-stsb"
)

model = SentenceTransformer(MODEL_NAME)

def embed_texts(texts):
    return model.encode(texts)

def embed_query(query):
    return model.encode([query])