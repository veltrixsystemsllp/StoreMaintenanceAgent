from collections.abc import Generator

from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.triage_service import TriageService
from app.infrastructure.db.session import get_db_session
from app.infrastructure.repositories.store_repository import StoreRepository
from app.infrastructure.repositories.ticket_repository import TicketRepository


def get_db() -> Generator[Session, None, None]:
    yield from get_db_session()


def get_triage_service(db: Session = Depends(get_db)) -> TriageService:
    return TriageService(db)


def get_store_repository(db: Session = Depends(get_db)) -> StoreRepository:
    return StoreRepository(db)


def get_ticket_repository(db: Session = Depends(get_db)) -> TicketRepository:
    return TicketRepository(db)
