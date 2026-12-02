import re

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class TicketCreate(BaseModel):
    store_id: str = Field(min_length=3, max_length=16, examples=["ST-1001"])
    ticket: str = Field(min_length=5, max_length=4000, description="Maintenance issue description")
    email: EmailStr | None = None
    whatsapp: str | None = Field(default=None, max_length=20)

    @field_validator("store_id")
    @classmethod
    def normalize_store_id(cls, value: str) -> str:
        store_id = value.strip().upper()
        if not re.fullmatch(r"ST-\d{4}", store_id):
            raise ValueError("store_id must match ST-#### (e.g. ST-1001)")
        return store_id

    @field_validator("ticket")
    @classmethod
    def clean_ticket(cls, value: str) -> str:
        text = " ".join(value.split())
        if len(text) < 5:
            raise ValueError("ticket must contain at least 5 non-whitespace characters")
        return text

    @field_validator("whatsapp")
    @classmethod
    def validate_whatsapp(cls, value: str | None) -> str | None:
        if value is None or value.strip() == "":
            return None
        cleaned = re.sub(r"[\s\-()]", "", value.strip())
        if cleaned.lower().startswith("whatsapp:"):
            cleaned = cleaned.split(":", 1)[1]
        if not re.fullmatch(r"\+?\d{10,15}", cleaned):
            raise ValueError("whatsapp must be international format, e.g. +919876543210")
        return cleaned if cleaned.startswith("+") else f"+{cleaned}"


class TicketOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    store_id: str
    ticket_text: str
    status: str
    result: str | None = None
    email: str | None = None
    whatsapp: str | None = None
    email_status: str | None = None
    whatsapp_status: str | None = None
    error_message: str | None = None


class TriageResponse(BaseModel):
    ticket_id: int
    store_id: str
    status: str
    result: str
    email_status: str | None = None
    whatsapp_status: str | None = None


class TicketListOut(BaseModel):
    items: list[TicketOut]
    total: int
