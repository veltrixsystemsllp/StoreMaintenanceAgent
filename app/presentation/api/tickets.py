from fastapi import APIRouter, Depends, HTTPException

from app.application.triage_service import TriageService
from app.core.exceptions import NotFoundError
from app.infrastructure.repositories.ticket_repository import TicketRepository
from app.presentation.deps import get_ticket_repository, get_triage_service
from app.schemas.ticket import TicketCreate, TicketListOut, TicketOut, TriageResponse

router = APIRouter(tags=["tickets"])


@router.post("/triage", response_model=TriageResponse)
def triage(
    payload: TicketCreate,
    service: TriageService = Depends(get_triage_service),
):
    try:
        return service.resolve(payload)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/tickets", response_model=TicketListOut)
def list_tickets(repo: TicketRepository = Depends(get_ticket_repository)):
    items = [
        TicketOut(
            id=t.id,
            store_id=t.store_id,
            ticket_text=t.ticket_text,
            status=t.status.value,
            result=t.result,
            email=t.email,
            whatsapp=t.whatsapp,
            email_status=t.email_status,
            whatsapp_status=t.whatsapp_status,
            error_message=t.error_message,
        )
        for t in repo.list_recent()
        if t.id is not None
    ]
    return TicketListOut(items=items, total=len(items))


@router.get("/tickets/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int, repo: TicketRepository = Depends(get_ticket_repository)):
    try:
        t = repo.get(ticket_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return TicketOut(
        id=t.id,
        store_id=t.store_id,
        ticket_text=t.ticket_text,
        status=t.status.value,
        result=t.result,
        email=t.email,
        whatsapp=t.whatsapp,
        email_status=t.email_status,
        whatsapp_status=t.whatsapp_status,
        error_message=t.error_message,
    )
