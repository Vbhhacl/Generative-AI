from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
embeddings = OpenAIEmbeddings(model="text-embedding-3-large",dimensions=64)

texts = [
    "Hellooooo",
    "I am beautiful",
    "You are studying"
]
#vector = embeddings.embed_query("You are going to learn GenAi")
vectors = embeddings.embed_documents(texts)

print(vectors)