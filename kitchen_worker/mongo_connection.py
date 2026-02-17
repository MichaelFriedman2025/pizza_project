from pymongo import MongoClient
import os

def mongo_connection():
    mongo_db = os.getenv("MONGO_DB","pizza_store")
    mongo_collection = os.getenv("MONGO_COLLECTION","oreders")
    mongo_uri = os.getenv("MONGO_URI","mongodb://localhost:27017")
    client = MongoClient(mongo_uri)
    mydb = client[mongo_db]
    collection = mydb[mongo_collection]
    return collection
