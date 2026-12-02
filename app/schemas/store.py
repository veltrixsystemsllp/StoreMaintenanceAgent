from pydantic import BaseModel, ConfigDict, Field


class AssetOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    asset_id: str
    asset_type: str
    criticality: str
    status: str
    last_service_days_ago: int | None = None


class StoreOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    store_id: str = Field(pattern=r"^ST-\d{4}$")
    name: str
    region: str
    format: str
    open_hours: str
    facilities_contact: str
    assets: list[AssetOut] = Field(default_factory=list)


class StoreListOut(BaseModel):
    items: list[StoreOut]
    total: int
