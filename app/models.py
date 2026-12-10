from datetime import datetime
from sqlalchemy import Index, String, Integer, DateTime, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class HireStaging(Base):
    __tablename__ = "hire_staging"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    legal_entity_id: Mapped[int] = mapped_column(Integer, nullable=False)
    state: Mapped[str] = mapped_column(String(20), nullable=False, default="Draft")

    # One JSON blob per form section; filled in gradually, can be half-done
    personal: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    core: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    work: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    section_status: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (Index("ix_hire_staging_state_updated", "state", "updated_at"),)