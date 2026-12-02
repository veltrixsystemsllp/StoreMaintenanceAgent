from sqlalchemy import select
from sqlalchemy.orm import Session

from app.infrastructure.db.models import AssetModel, PolicyModel, StoreModel
from app.tools import POLICY, STORES


def seed_reference_data(session: Session) -> None:
    """Idempotent seed of stores, assets, and default policy."""
    existing = session.scalar(select(StoreModel.store_id).limit(1))
    if not existing:
        for store_id, data in STORES.items():
            store = StoreModel(
                store_id=store_id,
                name=data["name"],
                region=data["region"],
                format=data["format"],
                open_hours=data["open_hours"],
                facilities_contact=data["facilities_contact"],
            )
            session.add(store)
            for asset_id, asset in data["assets"].items():
                session.add(
                    AssetModel(
                        store_id=store_id,
                        asset_id=asset_id,
                        asset_type=asset["type"],
                        criticality=asset["criticality"],
                        status=asset["status"],
                        last_service_days_ago=asset.get("last_service_days_ago"),
                    )
                )

    policy = session.scalar(select(PolicyModel).where(PolicyModel.name == "default"))
    if not policy:
        session.add(PolicyModel(name="default", content=POLICY))

    session.commit()
