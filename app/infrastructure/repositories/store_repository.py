from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.core.exceptions import NotFoundError
from app.domain.entities import AssetEntity, StoreEntity
from app.infrastructure.db.models import StoreModel


class StoreRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_stores(self) -> list[StoreEntity]:
        rows = self._session.scalars(
            select(StoreModel).options(selectinload(StoreModel.assets)).order_by(StoreModel.store_id)
        ).all()
        return [self._to_entity(row) for row in rows]

    def get_store(self, store_id: str) -> StoreEntity:
        row = self._session.scalar(
            select(StoreModel)
            .options(selectinload(StoreModel.assets))
            .where(StoreModel.store_id == store_id.strip().upper())
        )
        if not row:
            raise NotFoundError(f"Store {store_id} not found")
        return self._to_entity(row)

    def count(self) -> int:
        return int(self._session.scalar(select(func.count()).select_from(StoreModel)) or 0)

    @staticmethod
    def _to_entity(row: StoreModel) -> StoreEntity:
        return StoreEntity(
            store_id=row.store_id,
            name=row.name,
            region=row.region,
            format=row.format,
            open_hours=row.open_hours,
            facilities_contact=row.facilities_contact,
            assets=[
                AssetEntity(
                    asset_id=a.asset_id,
                    asset_type=a.asset_type,
                    criticality=a.criticality,
                    status=a.status,
                    last_service_days_ago=a.last_service_days_ago,
                )
                for a in row.assets
            ],
        )
