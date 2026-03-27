import streamlit as st
from openai import OpenAI

# Use Streamlit secrets (NO API key here)
client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"]
)

# Initialize messages
if "messages" not in st.session_state:
    st.session_state["messages"] = []

st.title("CHAT!!!!!!-BOT 🤖")

# Show chat history
for msg in st.session_state["messages"]:
    st.chat_message(msg["role"]).markdown(msg["content"])

# Input box
prompt = st.chat_input("Type your message here")

if prompt:

    # Save user message
    st.session_state["messages"].append(
        {"role": "user", "content": prompt}
    )

    st.chat_message("user").markdown(prompt)

    # Get response
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=st.session_state["messages"],
        max_tokens=300,
        temperature=0.7
    )

    reply = response.choices[0].message.content

    # Save assistant message
    st.session_state["messages"].append(
        {"role": "assistant", "content": reply}
    )

    st.chat_message("assistant").markdown(reply)