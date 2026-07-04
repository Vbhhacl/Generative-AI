from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel
from typing import List, Optional

load_dotenv()

model = ChatMistralAI(model="mistral-small-2603")


class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    director: Optional[str]
    cast: List[str]
    genre: List[str]
    rating: Optional[float]
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)



# prompt = ChatPromptTemplate.from_messages([

#     (

#         "system",

#         """

# You are an expert Information Extraction Assistant.



# Your task is to carefully analyze the given text and extract the most useful information.



# Instructions:

# - Read the text carefully.

# - Extract only information explicitly mentioned.

# - Do not make assumptions or invent facts.

# - Keep the response clear, organized, and concise.

# - If any information is missing, simply omit that section.

# - Write the summary in simple, natural language.



# Your response must contain the following sections:



# Title

# Short Summary

# Key Information

# People Mentioned

# Organizations

# Locations

# Important Dates or Years

# Numbers and Statistics

# Keywords

# Additional Insights



# Return only the extracted information.

# """

#     ),

#     (

#         "human",

#         """

# Analyze the following text.



# {text}

# """

#     )

# ])

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
Extract movie information from the given paragraph.

{format_instructions}
"""
        ),
        (
            "human",
            "{text}"
        ),
    ]
)

text = input("Enter your paragraph:\n\n")

final_prompt = prompt.invoke(
    {
        "text": text,
        "format_instructions": parser.get_format_instructions(),
    }
)

response = model.invoke(final_prompt)

#movie_data = parser.parse(response.content)
#print(movie_data)

print(response.content)