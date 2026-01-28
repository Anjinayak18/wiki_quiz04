from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.sqlite import JSON
from .database import Base

class Quiz(Base):
    __tablename__ = "quizzes"
    id = Column(Integer, primary_key=True)
    url = Column(String, unique=True)
    title = Column(String)
    summary = Column(String)
    data = Column(JSON)
