from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# Using the Llama-8B distilled version of DeepSeek-R1
llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1-Distill-Llama-8B",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)

response = model.invoke("who are you?")
print(response.content)