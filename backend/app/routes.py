from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
from .models import Quiz
from .scraper import scrape_wikipedia
from .llm import generate_quiz

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/generate")
def generate(url: str, db: Session = Depends(get_db)):
    title, text, sections = scrape_wikipedia(url)
    result = generate_quiz(text)
    quiz = Quiz(url=url, title=title, summary=result["summary"],
        data={"sections":sections,"quiz":result["quiz"],"related_topics":result["related_topics"]})
    db.add(quiz); db.commit(); db.refresh(quiz)
    return quiz

@router.get("/history")
def history(db: Session = Depends(get_db)):
    return db.query(Quiz).all()

@router.get("/quiz/{quiz_id}")
def quiz_detail(quiz_id: int, db: Session = Depends(get_db)):
    return db.query(Quiz).filter(Quiz.id==quiz_id).first()
