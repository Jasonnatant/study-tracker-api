from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Study Tracker API")

class StudySession(BaseModel):
    subject: str
    topic: str
    minutes: int
    notes: str = ""

sessions: List[StudySession] = []

@app.get("/")
def home():
    return {"message": "Study Tracker API is running"}

@app.post("/sessions")
def add_session(session: StudySession):
    sessions.append(session)
    return {
        "message": "Study session added",
        "session": session
    }

@app.get("/sessions")
def get_sessions():
    return sessions

@app.get("/sessions/{session_id}")
def get_session(session_id: int):
    if session_id < 0 or session_id >= len(sessions):
        raise HTTPException(status_code=404, detail="Session not found")
    return sessions[session_id]

@app.get("/stats/total-time")
def total_time():
    total_minutes = sum(session.minutes for session in sessions)
    return {
        "total_minutes": total_minutes,
        "total_hours": round(total_minutes / 60, 2)
    }

@app.get("/stats/by-subject/{subject}")
def time_by_subject(subject: str):
    total = sum(
        session.minutes 
        for session in sessions 
        if session.subject.lower() == subject.lower()
    )

    return {
        "subject": subject,
        "total_minutes": total,
        "total_hours": round(total / 60, 2)
    }