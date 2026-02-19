from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from app.core.database import Base


class Dataset(Base):
    __tablename__ = "datasets"

    fqn = Column(String(255), primary_key=True, index=True)
    connection_name = Column(String(100), nullable=False)
    database_name = Column(String(100), nullable=False)
    schema_name = Column(String(100), nullable=False)
    table_name = Column(String(100), nullable=False)
    source_type = Column(String(50), nullable=False)

    # Relationships
    columns = relationship(
        "ColumnModel",
        back_populates="dataset",
        cascade="all, delete-orphan"
    )
