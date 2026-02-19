from pydantic import BaseModel, Field, validator
from typing import List

# Column Schemas

class ColumnCreate(BaseModel):
    name: str = Field(..., example="order_id")
    type: str = Field(..., example="int")


class ColumnResponse(BaseModel):
    name: str
    type: str

    class Config:
        orm_mode = True


# Dataset Schemas

class DatasetCreate(BaseModel):
    fqn: str = Field(
        ...,
        example="snowflake.sales.public.orders",
        description="Fully Qualified Name in format connection.database.schema.table"
    )
    source_type: str = Field(..., example="MySQL")
    columns: List[ColumnCreate]

    @validator("fqn")
    def validate_fqn(cls, value):
        parts = value.split(".")
        if len(parts) != 4:
            raise ValueError("FQN must be in format connection.database.schema.table")
        return value


class DatasetResponse(BaseModel):
    fqn: str
    source_type: str
    columns: List[ColumnResponse]
    upstream: List[str] = []
    downstream: List[str] = []

    class Config:
        orm_mode = True
