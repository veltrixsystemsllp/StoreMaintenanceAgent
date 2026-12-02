from fastapi import APIRouter, Depends, HTTPException

from app.core.exceptions import NotFoundError
from app.infrastructure.repositories.store_repository import StoreRepository
from app.presentation.deps import get_store_repository
from app.schemas.store import AssetOut, StoreListOut, StoreOut

router = APIRouter(prefix="/stores", tags=["stores"])


@router.get("", response_model=StoreListOut)
def list_stores(repo: StoreRepository = Depends(get_store_repository)):
    stores = repo.list_stores()
    items = [
        StoreOut(
            store_id=s.store_id,
            name=s.name,
            region=s.region,
            format=s.format,
            open_hours=s.open_hours,
            facilities_contact=s.facilities_contact,
            assets=[
                AssetOut(
                    asset_id=a.asset_id,
                    asset_type=a.asset_type,
                    criticality=a.criticality,
                    status=a.status,
                    last_service_days_ago=a.last_service_days_ago,
                )
                for a in s.assets
            ],
        )
        for s in stores
    ]
    return StoreListOut(items=items, total=len(items))


@router.get("/{store_id}", response_model=StoreOut)
def get_store(store_id: str, repo: StoreRepository = Depends(get_store_repository)):
    try:
        s = repo.get_store(store_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return StoreOut(
        store_id=s.store_id,
        name=s.name,
        region=s.region,
        format=s.format,
        open_hours=s.open_hours,
        facilities_contact=s.facilities_contact,
        assets=[
            AssetOut(
                asset_id=a.asset_id,
                asset_type=a.asset_type,
                criticality=a.criticality,
                status=a.status,
                last_service_days_ago=a.last_service_days_ago,
            )
            for a in s.assets
        ],
    )
