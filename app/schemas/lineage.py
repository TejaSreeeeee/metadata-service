from pydantic import BaseModel


class LineageCreate(BaseModel):
    source_fqn: str
    target_fqn: str
