from fastapi import APIRouter
from schemas.hello_schema import HelloSchema, HelloPost
from services.hello_service import helloService
from schemas.response_schema import ResponseSchema

hello_router = APIRouter()

@hello_router.post("/hello", response_model=ResponseSchema)
async def say_hello(request: HelloSchema) -> ResponseSchema:
    result = helloService.say_hello(request.name)
    return ResponseSchema(data=result)

@hello_router.get("/hello/{doc_id}", response_model=ResponseSchema)
async def get_data(request: HelloPost) -> ResponseSchema:
    data = helloService.get_data(request.doc_id) # Tự động ném lỗi nếu có vấn đề

    return ResponseSchema(data=data)
