import streamlit as st
from openai import OpenAI
from streamlit_chat import message

# Initialize OpenAI client
client = OpenAI(api_key="Enter open AI key")

st.title("Custom Chatbot")


# 1️⃣ BOT NAME INPUT (TOP OF PAGE)
bot_name = st.text_input("Name your bot:", value="Abichatbot")

# 2️⃣ SYSTEM INSTRUCTIONS FOR INTELLIGENT BOT
SYSTEM_PROMPT = f"""
You are {bot_name}, an intelligent, helpful, friendly AI assistant.
Respond professionally and clearly.
When you are asked a question you dont know, simply respond 'I have no idea'
"""


# ---------------- SESSION STATE SETUP ----------------
if "user_input" not in st.session_state:
    st.session_state["user_input"] = []

if "openai_response" not in st.session_state:
    st.session_state["openai_response"] = []


# 3️⃣ GPT FUNCTION
def api_calling(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content


# ---------------- DISPLAY CHAT HISTORY FIRST ----------------
if st.session_state["user_input"]:
    for i in range(len(st.session_state["user_input"])):

        # USER MESSAGE
        message(
            st.session_state["user_input"][i],
            is_user=True,
            key=f"user_{i}",
            avatar_style="icons"
        )

        # BOT MESSAGE
        message(
            st.session_state["openai_response"][i],
            key=f"bot_{i}",
            avatar_style="miniavs"
        )


# ⭐⭐⭐ INPUT BOX AT BOTTOM ⭐⭐⭐
def get_text():
    return st.text_input("Write your message here...", key="input_box")

user_input = get_text()


# ---------------- PROCESS AND STORE MESSAGE ----------------
if user_input:
    output = api_calling(user_input)

    st.session_state["user_input"].append(user_input)
    st.session_state["openai_response"].append(output)

    st.rerun()  # refresh page to push input to bottom