from langchain_huggingface import HuggingFaceEmbeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

texts = [
    "Hellooooo",
    "I am beautiful",
    "You are studying"
]
#vector = embeddings.embed_query("You are going to learn GenAi")
vectors = embeddings.embed_documents(texts)

print(vectors)