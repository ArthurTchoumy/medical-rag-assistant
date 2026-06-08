from fastapi import FastAPI

app = FastAPI(
    title="Medical RAG API",
    version="1.0"
)

@app.get("/")
def root():
    return {"message": "Medical RAG API"}

@app.get("/health")
def health():
    return {"status": "healthy"}