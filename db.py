from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

def getCollection(port):
    try:
        client = MongoClient('localhost', port)
        db = client['291db']
        return db['furniture']
    except ConnectionFailure:
        print(f"MongoDB Connection Failed on Port {port}.")
        exit(1)
    except Exception as e:
        print(f"Unexpected Error Occured: {e}")
        exit(1)

