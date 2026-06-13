from fastapi import FastAPI
from database import SessionLocal, Thread, Message

import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")
app = FastAPI()


@app.get("/")
def home():
    return {"message": "Backend Running"}


@app.post("/thread")
def create_thread(title: str):
    db = SessionLocal()

    thread = Thread(title=title)

    db.add(thread)
    db.commit()
    db.refresh(thread)

    return {
        "id": thread.id,
        "title": thread.title
    }


@app.get("/threads")
def get_threads():
    db = SessionLocal()

    threads = db.query(Thread).all()

    return [
        {
            "id": t.id,
            "title": t.title
        }
        for t in threads
    ]


@app.post("/message")
def add_message(thread_id: int, role: str, content: str):
    db = SessionLocal()

    msg = Message(
        thread_id=thread_id,
        role=role,
        content=content
    )

    db.add(msg)
    db.commit()

    return {"status": "saved"}


@app.get("/messages/{thread_id}")
def get_messages(thread_id: int):
    db = SessionLocal()

    messages = db.query(Message).filter(
        Message.thread_id == thread_id
    ).all()

    return [
        {
            "role": m.role,
            "content": m.content
        }
        for m in messages
    ]


@app.post("/chat")
def chat(thread_id: int, message: str):

    db = SessionLocal()

    # Save user message
    db.add(
        Message(
            thread_id=thread_id,
            role="user",
            content=message
        )
    )
    db.commit()

    # Universal memory
    all_messages = db.query(Message).all()

    context = "\n".join(
        [f"{m.role}: {m.content}" for m in all_messages]
    )

    prompt = f"""
Previous conversations:

{context}

Current message:
{message}
"""

    try:
        response = model.generate_content(prompt)
        ai_reply = response.text

    except Exception as e:
        return {
            "error": str(e)
        }

    # Save AI response
    db.add(
        Message(
            thread_id=thread_id,
            role="assistant",
            content=ai_reply
        )
    )

    db.commit()

    return {
        "reply": ai_reply
    }