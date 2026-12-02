from sqlalchemy import select
from sqlalchemy.orm import Session

from app.infrastructure.db.models import PolicyModel
from app.tools import POLICY


class PolicyRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def get_default_policy(self) -> str:
        row = self._session.scalar(select(PolicyModel).where(PolicyModel.name == "default"))
        if not row:
            return POLICY
        return row.content
