from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///chat.db")

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Thread(Base):
    __tablename__ = "threads"

    id = Column(Integer, primary_key=True)
    title = Column(String)

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    thread_id = Column(Integer)
    role = Column(String)
    content = Column(Text)

Base.metadata.create_all(engine)