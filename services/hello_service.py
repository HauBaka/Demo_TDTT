from core.exceptions import *
from externals.SerpAPI import serp_api
from repositories.hello_repo import helloRepo
from loguru import logger
class HelloService:
    def __init__(self):
        pass
 
    def say_hello(self, name: str) -> dict:
        result = {"message": f"Hello, {name}!"}
        id = helloRepo.add_hello_data(result)
        
        logger.info(f"Data added with ID: {id}")

        return result
    

    def get_data(self, doc_id: str) -> dict | None:
        try:
            data = helloRepo.get_hello_data(doc_id)
        except Exception as e:
            raise DatabaseError(f"Error occurred while fetching data: {str(e)}")
        if data is None:
            raise NotFoundError(f"No data found for ID: {doc_id}")
        
        return data
helloService = HelloService()