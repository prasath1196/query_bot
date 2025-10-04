from pydantic import BaseModel


class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    query: str
    result: str
    tables: list[str]
    columns: list[str]
    rows: list[dict]
