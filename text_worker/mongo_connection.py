from pymongo import MongoClient
import os

def mongo_connection():
    mongo_db = os.getenv("MONGO_DB","pizza_store")
    mongo_collection = os.getenv("MONGO_COLLECTION","orders")
    mongo_uri = os.getenv("MONGO_URI","mongodb://localhost:27017")
    client = MongoClient(mongo_uri)
    mydb = client[mongo_db]
    collection = mydb[mongo_collection]
    return collection

def update_fild_in_mongo(id,fild_name,data_to_update):
    collection = mongo_connection()
    filter_query = {"order_id":id}
    update_query = {"$set":{fild_name:data_to_update}}
    collection.update_one(filter_query,update_query)
