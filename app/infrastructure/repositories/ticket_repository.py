from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.domain.entities import TicketEntity, TicketStatus
from app.infrastructure.db.models import TicketModel


class TicketRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(
        self,
        *,
        store_id: str,
        ticket_text: str,
        email: str | None,
        whatsapp: str | None,
    ) -> TicketEntity:
        row = TicketModel(
            store_id=store_id,
            ticket_text=ticket_text,
            status=TicketStatus.PENDING.value,
            email=email,
            whatsapp=whatsapp,
        )
        self._session.add(row)
        self._session.commit()
        self._session.refresh(row)
        return self._to_entity(row)

    def mark_completed(
        self,
        ticket_id: int,
        *,
        result: str,
        email_status: str | None,
        whatsapp_status: str | None,
    ) -> TicketEntity:
        row = self._get_row(ticket_id)
        row.status = TicketStatus.COMPLETED.value
        row.result = result
        row.email_status = email_status
        row.whatsapp_status = whatsapp_status
        row.error_message = None
        self._session.commit()
        self._session.refresh(row)
        return self._to_entity(row)

    def mark_failed(self, ticket_id: int, error_message: str) -> TicketEntity:
        row = self._get_row(ticket_id)
        row.status = TicketStatus.FAILED.value
        row.error_message = error_message
        self._session.commit()
        self._session.refresh(row)
        return self._to_entity(row)

    def get(self, ticket_id: int) -> TicketEntity:
        return self._to_entity(self._get_row(ticket_id))

    def list_recent(self, limit: int = 50) -> list[TicketEntity]:
        rows = self._session.scalars(
            select(TicketModel).order_by(TicketModel.id.desc()).limit(limit)
        ).all()
        return [self._to_entity(row) for row in rows]

    def count(self) -> int:
        return int(self._session.scalar(select(func.count()).select_from(TicketModel)) or 0)

    def _get_row(self, ticket_id: int) -> TicketModel:
        row = self._session.get(TicketModel, ticket_id)
        if not row:
            raise NotFoundError(f"Ticket {ticket_id} not found")
        return row

    @staticmethod
    def _to_entity(row: TicketModel) -> TicketEntity:
        return TicketEntity(
            id=row.id,
            store_id=row.store_id,
            ticket_text=row.ticket_text,
            status=TicketStatus(row.status),
            result=row.result,
            email=row.email,
            whatsapp=row.whatsapp,
            email_status=row.email_status,
            whatsapp_status=row.whatsapp_status,
            error_message=row.error_message,
            created_at=row.created_at,
            updated_at=row.updated_at,
        )
