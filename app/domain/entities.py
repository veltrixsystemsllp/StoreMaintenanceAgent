from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum


class TicketStatus(StrEnum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass(slots=True)
class AssetEntity:
    asset_id: str
    asset_type: str
    criticality: str
    status: str
    last_service_days_ago: int | None = None


@dataclass(slots=True)
class StoreEntity:
    store_id: str
    name: str
    region: str
    format: str
    open_hours: str
    facilities_contact: str
    assets: list[AssetEntity] = field(default_factory=list)

    def to_facts_dict(self) -> dict:
        return {
            "store_id": self.store_id,
            "name": self.name,
            "region": self.region,
            "format": self.format,
            "open_hours": self.open_hours,
            "facilities_contact": self.facilities_contact,
            "assets": {
                a.asset_id: {
                    "type": a.asset_type,
                    "criticality": a.criticality,
                    "status": a.status,
                    "last_service_days_ago": a.last_service_days_ago,
                }
                for a in self.assets
            },
        }


@dataclass(slots=True)
class TicketEntity:
    id: int | None
    store_id: str
    ticket_text: str
    status: TicketStatus
    result: str | None = None
    email: str | None = None
    whatsapp: str | None = None
    email_status: str | None = None
    whatsapp_status: str | None = None
    error_message: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
