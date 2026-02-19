from sqlalchemy import Column, String, Integer, ForeignKey, UniqueConstraint
from app.core.database import Base


class Lineage(Base):
    __tablename__ = "lineage"

    id = Column(Integer, primary_key=True, index=True)

    source_fqn = Column(
        String(255),
        ForeignKey("datasets.fqn", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    target_fqn = Column(
        String(255),
        ForeignKey("datasets.fqn", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    __table_args__ = (
        UniqueConstraint(
            "source_fqn",
            "target_fqn",
            name="uq_lineage_edge"
        ),
    )
