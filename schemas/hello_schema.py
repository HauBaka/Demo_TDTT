from pydantic import BaseModel

class HelloSchema(BaseModel):
    name: str

class HelloPost(BaseModel):
    doc_id: str