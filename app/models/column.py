from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.core.database import Base


class ColumnModel(Base):
    __tablename__ = "columns"

    id = Column(Integer, primary_key=True, index=True)

    dataset_fqn = Column(
        String(255),
        ForeignKey("datasets.fqn", ondelete="CASCADE"),
        nullable=False
    )

    name = Column(String(100), nullable=False)
    type = Column(String(100), nullable=False)

    dataset = relationship("Dataset", back_populates="columns")

    __table_args__ = (
        UniqueConstraint(
            "dataset_fqn",
            "name",
            name="uq_column_per_dataset"
        ),
    )
