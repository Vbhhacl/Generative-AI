# from dotenv import load_dotenv
# import streamlit as st
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_mistralai import ChatMistralAI

# # Load environment variables
# load_dotenv()

# # Configure page
# st.set_page_config(
#     page_title="Information Extraction Assistant",
#     page_icon="🧠",
#     layout="centered"
# )

# # ---------------- CSS ---------------- #
# st.markdown("""
# <style>

# .main {
#     background-color: #f5f7fb;
# }

# h1 {
#     text-align: center;
#     color: #1f2937;
#     font-weight: 700;
# }

# .subtitle {
#     text-align: center;
#     color: #6b7280;
#     margin-bottom: 25px;
# }

# .stTextArea textarea {
#     border-radius: 12px;
#     border: 1px solid #d1d5db;
#     font-size: 16px;
# }

# div.stButton > button {
#     width: 100%;
#     background-color: #2563eb;
#     color: white;
#     border: none;
#     border-radius: 10px;
#     padding: 0.7rem;
#     font-size: 17px;
#     font-weight: 600;
# }

# div.stButton > button:hover {
#     background-color: #1d4ed8;
#     color: white;
# }

# .result-box {
#     background: white;
#     border-radius: 12px;
#     padding: 20px;
#     border: 1px solid #e5e7eb;
#     box-shadow: 0 4px 12px rgba(0,0,0,0.05);
#     white-space: pre-wrap;
#     color: #111827;
#     font-size: 15px;
# }

# </style>
# """, unsafe_allow_html=True)

# # ---------------- Model ---------------- #
# model = ChatMistralAI(
#     model="mistral-small-2603"
# )

# # ---------------- Prompt ---------------- #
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

# chain = prompt | model

# # ---------------- UI ---------------- #
# st.title("🧠 Information Extraction Assistant")

# st.markdown(
#     '<p class="subtitle">Paste any paragraph and extract the most useful information.</p>',
#     unsafe_allow_html=True
# )

# text = st.text_area(
#     "Enter Text",
#     height=250,
#     placeholder="Paste your paragraph here..."
# )

# if st.button("Extract Information"):

#     if text.strip() == "":
#         st.warning("Please enter some text.")
#     else:
#         with st.spinner("Analyzing..."):
#             response = chain.invoke({"text": text})

#         st.markdown("### Extracted Information")

#         st.markdown(
#             f"""
# <div class="result-box">
# {response.content}
# </div>
# """,
#             unsafe_allow_html=True
#         )

import streamlit as st
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from langchain_core.output_parsers import PydanticOutputParser

from pydantic import BaseModel
from typing import List, Optional

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="🎬 Movie Information Extractor",
    page_icon="🎬",
    layout="centered",
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown(
    """
<style>

.main {
    padding-top:2rem;
}

.stTextArea textarea{
    font-size:16px;
}

.result-box{
    padding:20px;
    border-radius:10px;
    background:#f5f5f5;
}

</style>
""",
    unsafe_allow_html=True,
)

# -----------------------------
# LangChain Model
# -----------------------------
model = ChatMistralAI(model="mistral-small-2603")


# -----------------------------
# Pydantic Schema
# -----------------------------
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    director: Optional[str]
    cast: List[str]
    genre: List[str]
    rating: Optional[float]
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)

# -----------------------------
# Prompt
# -----------------------------
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert movie information extraction assistant.

Extract movie information from the given paragraph.

{format_instructions}
""",
        ),
        (
            "human",
            "{text}",
        ),
    ]
)

# -----------------------------
# UI
# -----------------------------
st.title("🎬 Movie Information Extractor")

st.write(
    "Paste any paragraph describing a movie and the AI will extract structured information."
)

text = st.text_area(
    "Movie Description",
    height=250,
    placeholder="Example:\nInception is a 2010 science fiction film directed by Christopher Nolan starring Leonardo DiCaprio...",
)

if st.button("Extract Information", use_container_width=True):

    if not text.strip():
        st.warning("Please enter a movie description.")
        st.stop()

    with st.spinner("Extracting information..."):

        try:

            final_prompt = prompt.invoke(
                {
                    "text": text,
                    "format_instructions": parser.get_format_instructions(),
                }
            )

            response = model.invoke(final_prompt)

            movie = parser.parse(response.content)

            st.success("Extraction Complete!")

            st.subheader("🎬 Movie Details")

            st.json(movie.model_dump())

        except Exception as e:
            st.error("Failed to extract information.")
            st.exception(e)