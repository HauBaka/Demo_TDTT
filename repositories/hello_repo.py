from core.database import get_db
import time
from core.exceptions import DatabaseError

class HelloRepository:
    def __init__(self):
        pass

    @property
    def collection(self):
        return get_db().collection("hello")
    
    def add_hello_data(self, data: dict) -> str:
        data['timestamp'] = time.time()
        doc_ref = self.collection.document()
        doc_ref.set(data)
        return doc_ref.id

    def get_hello_data(self, doc_id: str) -> dict | None:
        try:
            doc_ref = self.collection.document(doc_id)
            doc = doc_ref.get() 
            
            if doc.exists: # type: ignore
                return doc.to_dict() # type: ignore # Nếu rỗng thì trả về {}
            
            return None # Nếu không tồn tại thì trả về None
        
        except Exception as e:
            raise DatabaseError(f"Error occurred while fetching data: {str(e)}") # Nếu có lỗi kết nối hoặc truy vấn

helloRepo = HelloRepository()