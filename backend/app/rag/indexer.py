import chromadb

client = chromadb.HttpClient(
    host="chroma",
    port=8000
)

collection = client.get_or_create_collection(
    name="medical_documents"
)

def index_chunks(chunks, embeddings):

    collection.add(
        ids=[
            f"chunk_{i}"
            for i in range(len(chunks))
        ],
        documents=[
            chunk.page_content
            for chunk in chunks
        ],
        embeddings=embeddings.tolist()
    )

    print("Documents stockés :", collection.count())