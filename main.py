from fastapi import FastAPI
from pydantic import BaseModel
from triage_engine import analyze_ticket
from database import init_db, SessionLocal, Ticket

app = FastAPI()

init_db()

class TicketRequest(BaseModel):
    title: str
    description: str

@app.get("/")
def read_root():
    return {"message": "AI Ticket Triage Assistant Running"}

@app.post("/analyze-ticket")
def analyze(ticket: TicketRequest):
    result = analyze_ticket(ticket.title, ticket.description)

    if "error" not in result:
        db = SessionLocal()
        db_ticket = Ticket(
            title=ticket.title,
            description=ticket.description,
            category=result["category"],
            severity=result["severity"],
            priority_score=result["priority_score"],
            reason=result["reason"],
        )
        db.add(db_ticket)
        db.commit()
        db.close()

    return result

