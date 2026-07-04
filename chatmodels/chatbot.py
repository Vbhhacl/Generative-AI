# from dotenv import load_dotenv

# from langchain_mistralai import ChatMistralAI
# from langchain_core.messages import (
#     HumanMessage,
#     SystemMessage,
#     AIMessage,
# )

# load_dotenv()

# model = ChatMistralAI(
#     model="mistral-small-2603",
#     temperature=0.9
# )


# class ChatBot:

#     def __init__(self, personality):

#         prompts = {
#             "1": "You are a funny AI agent. Always reply humorously.",
#             "2": "You are an angry AI agent. Reply in an irritated and sarcastic tone, but never use abusive or offensive language.",
#             "3": "You are a sad, depressed AI agent. Give responses in a gloomy and melancholic tone."
#         }

#         self.messages = [
#             SystemMessage(content=prompts.get(personality, prompts["1"]))
#         ]

#     def chat(self, prompt):

#         self.messages.append(
#             HumanMessage(content=prompt)
#         )

#         response = model.invoke(self.messages)

#         self.messages.append(
#             AIMessage(content=response.content)
#         )

#         return response.content


# print("========== AI ChatBot ==========")
# print("1. Funny AI 😂")
# print("2. Angry AI 😠")
# print("3. Sad AI 😢")

# choice = input("Choose your AI (1-3): ")

# bot = ChatBot(choice)

# print("\nType 0 to exit.\n")

# while True:

#     prompt = input("You: ")

#     if prompt == "0":
#         print("Goodbye!")
#         break

#     reply = bot.chat(prompt)

#     print("Bot:", reply)

from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    AIMessage,
)

load_dotenv()

model = ChatMistralAI(
    model="mistral-small-2603",
    temperature=0.9
)


class ChatBot:

    def __init__(self, personality):

        prompts = {
            "Funny 😂": "You are a funny AI agent. Always reply humorously.",
            "Angry 😠": "You are an angry AI agent. Reply in an irritated and sarcastic tone, but never use abusive or offensive language.",
            "Sad 😢": "You are a sad, depressed AI agent. Give responses in a gloomy and melancholic tone."
        }

        self.messages = [
            SystemMessage(content=prompts[personality])
        ]

    def chat(self, prompt):

        self.messages.append(HumanMessage(content=prompt))

        response = model.invoke(self.messages)

        self.messages.append(AIMessage(content=response.content))

        return response.content