
WIKIPEDIA QUIZ GENERATOR – FINAL SUBMISSION VERSION

FEATURES
- Wikipedia URL input
- Quiz generation (5 questions, 4 options)
- Take Quiz mode (answers hidden until submit)
- Score calculation
- History + Details modal
- Attractive UI
- SQLite auto DB
- Safe Wikipedia scraping (User-Agent)

RUN BACKEND
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

RUN FRONTEND
cd frontend
python -m http.server 5500

Open: http://localhost:5500
