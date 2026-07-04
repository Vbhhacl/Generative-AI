import streamlit as st
from chatbot import ChatBot

st.set_page_config(
    page_title="AI Personality Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
    background:#0E1117;
}

.big-title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:white;
}

.subtitle{
    text-align:center;
    color:#BBBBBB;
    font-size:18px;
    margin-bottom:25px;
}

.personality-box{
    padding:15px;
    border-radius:12px;
    background:#1C1F26;
}

</style>
""", unsafe_allow_html=True)

st.markdown("<div class='big-title'> AI Personality Chatbot</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Choose a personality and start chatting!</div>", unsafe_allow_html=True)

with st.sidebar:

    st.title("⚙ Settings")

    personality = st.radio(
        "Choose Personality",
        [
            "Funny 😂",
            "Angry 😠",
            "Sad 😢"
        ]
    )

    if st.button("🧹 Clear Chat"):

        st.session_state.bot = ChatBot(personality)
        st.session_state.history = []
        st.rerun()

if "bot" not in st.session_state:

    st.session_state.bot = ChatBot(personality)

if st.session_state.bot.messages[0].content != ChatBot(personality).messages[0].content:
    st.session_state.bot = ChatBot(personality)
    st.session_state.history = []

if "history" not in st.session_state:
    st.session_state.history = []

for sender, msg in st.session_state.history:

    with st.chat_message(sender):
        st.markdown(msg)

prompt = st.chat_input("Type your message...")

if prompt:

    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.history.append(("user", prompt))

    reply = st.session_state.bot.chat(prompt)

    st.session_state.history.append(("assistant", reply))

    with st.chat_message("assistant"):
        st.markdown(reply)