from sqlalchemy.orm import Session

from app.crew import run_ticket
from app.emailer import send_email
from app.infrastructure.repositories.policy_repository import PolicyRepository
from app.infrastructure.repositories.store_repository import StoreRepository
from app.infrastructure.repositories.ticket_repository import TicketRepository
from app.schemas.ticket import TicketCreate, TriageResponse
from app.whatsapp import send_whatsapp


class TriageService:
    def __init__(self, session: Session) -> None:
        self._stores = StoreRepository(session)
        self._tickets = TicketRepository(session)
        self._policies = PolicyRepository(session)

    def resolve(self, payload: TicketCreate) -> TriageResponse:
        store = self._stores.get_store(payload.store_id)
        store_facts = str(store.to_facts_dict())
        policy = self._policies.get_default_policy()

        ticket = self._tickets.create(
            store_id=store.store_id,
            ticket_text=payload.ticket,
            email=str(payload.email) if payload.email else None,
            whatsapp=payload.whatsapp,
        )

        try:
            result = run_ticket(
                store_id=store.store_id,
                ticket=payload.ticket,
                store_facts=store_facts,
                policy=policy,
            )
        except Exception as exc:
            self._tickets.mark_failed(ticket.id, str(exc))
            raise

        email_status = None
        if payload.email:
            try:
                send_email(str(payload.email), f"Maintenance update for store {store.store_id}", result)
                email_status = f"Email sent to {payload.email}"
            except Exception as exc:
                email_status = f"Email failed: {exc}"

        whatsapp_status = None
        if payload.whatsapp:
            try:
                send_whatsapp(payload.whatsapp, f"Maintenance update for store {store.store_id}\n\n{result}")
                whatsapp_status = f"WhatsApp sent to {payload.whatsapp}"
            except Exception as exc:
                whatsapp_status = f"WhatsApp failed: {exc}"

        saved = self._tickets.mark_completed(
            ticket.id,
            result=result,
            email_status=email_status,
            whatsapp_status=whatsapp_status,
        )

        return TriageResponse(
            ticket_id=saved.id or ticket.id,
            store_id=saved.store_id,
            status=saved.status.value,
            result=saved.result or result,
            email_status=saved.email_status,
            whatsapp_status=saved.whatsapp_status,
        )
