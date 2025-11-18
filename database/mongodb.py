from pymongo import MongoClient

from core.config import setting
from helper.ErrorHelper import handle_errors

class MongoDBManager:
    def __init__(self, uri: str = None, db_name: str = None):
        self.uri = uri or setting.MONGODB_URL
        self.db_name = db_name
        self.client = None
        self.database = None

    @handle_errors
    def connect(self) -> bool:
        print('Connect database success ^=^')
        self.client = MongoClient(self.uri, serverSelectionTimeoutMS=5000)
        self.client.admin.command('ping')
        self.database = self.client[self.db_name]
    
    @handle_errors
    def disconnect(self) -> None:
        if self.client:
            print("Good bye :((")
            self.client.close()
    @handle_errors
    def get_collection(self, name: str):
        return self.database[name]