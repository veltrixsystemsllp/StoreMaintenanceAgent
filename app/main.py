from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.crew import run_ticket
from app.emailer import send_email

app = FastAPI(title="CrewAI FDE Agent")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class TicketRequest(BaseModel):
    order_id: str
    ticket: str
    email: str | None = None


class TicketResponse(BaseModel):
    result: str
    email_status: str | None = None


@app.get("/", include_in_schema=False)
def ui():
    return FileResponse(Path(__file__).resolve().parent.parent / "index.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/triage", response_model=TicketResponse)
def triage(req: TicketRequest):
    try:
        result = run_ticket(req.order_id, req.ticket)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    email_status = None
    if req.email:
        try:
            send_email(req.email, f"Update on your order {req.order_id}", result)
            email_status = f"Email sent to {req.email}"
        except Exception as exc:
            email_status = f"Email failed: {exc}"
    return TicketResponse(result=result, email_status=email_status)


