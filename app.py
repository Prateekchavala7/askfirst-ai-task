import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.title("AI Chat Assistant")

# Create Thread
st.subheader("Create Thread")

title = st.text_input("Thread Title")

if st.button("Create Thread"):
    r = requests.post(
        f"{BACKEND_URL}/thread",
        params={"title": title}
    )

    st.success(r.json())

# View Threads
st.subheader("Available Threads")

if st.button("Load Threads"):
    r = requests.get(f"{BACKEND_URL}/threads")
    st.json(r.json())

# Chat
st.subheader("Chat")

thread_id = st.number_input(
    "Thread ID",
    min_value=1,
    step=1
)

message = st.text_input("Message")

if st.button("Send Message"):

    r = requests.post(
        f"{BACKEND_URL}/chat",
        params={
            "thread_id": thread_id,
            "message": message
        }
    )

    st.json(r.json())

# View Messages
st.subheader("Thread Messages")

view_id = st.number_input(
    "View Thread",
    min_value=1,
    step=1,
    key="view"
)

if st.button("Load Messages"):

    r = requests.get(
        f"{BACKEND_URL}/messages/{view_id}"
    )

    st.json(r.json())