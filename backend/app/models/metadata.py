from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.config.database import Base


class CaseMetadata(Base):
    __tablename__ = "metadata"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    casefile_id: Mapped[int] = mapped_column(ForeignKey("casefiles.id"), nullable=False, index=True)
    meta_key: Mapped[str] = mapped_column(String(100), nullable=False)
    meta_value: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False,
    )

    casefile = relationship("CaseFile", back_populates="metadata_entries")
