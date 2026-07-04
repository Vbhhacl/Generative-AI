from dotenv import load_dotenv
#from langchain.chat_models import init_chat_model
#from langchain_openai import ChatOpenAI
from langchain_mistralai import ChatMistralAI

load_dotenv()  # Load environment variables from .env file

#model=init_chat_model("groq:meta-llama/llama-4-scout-17b-16e-instruct") #groq is freee;) 
 # Initialize the chat model
#model = ChatOpenAI(model = "gpt-4.1")  # Initialize the chat model using ChatOpenAI

model = ChatMistralAI(model="mistral-small-2603",temperature=0.9,max_tokens=20)  # Initialize the chat model using ChatMistralAI

#print(model)  # Print the model object to verify initialization

response = model.invoke("write a paragraph about machine")  

#print(response)  # Print the response from the model

print(response.content)  # Print the content of the response