from pydantic import BaseModel

class EmailRequest(BaseModel):
    email: str
    name: str       # <--- NEW FIELD
    subject: str
    body: str

class SearchRequest(BaseModel):
    query: str
    sector: str