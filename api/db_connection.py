import os
from pymongo import MongoClient
from confluent_kafka import Producer,Consumer
from redis import Redis

class Connectiones:

    @staticmethod
    def mongo_connection():
        mongo_db = os.getenv("MONGO_DB","pizza_store")
        mongo_collection = os.getenv("MONGO_COLLECTION","oreders")
        mongo_uri = os.getenv("MONGO_URI","mongodb://localhost:27017")
        client = MongoClient(mongo_uri)
        mydb = client[mongo_db]
        collection = mydb[mongo_collection]
        return collection
    
    @staticmethod
    def redis_connection():
        host = os.getenv("REDIS_HOST","localhost")
        r = Redis(host= host,decode_responses = True)
        return r

    @staticmethod
    def kafka_producer_connection():
        kafka_uri = os.getenv("KAFKA_URI","localhost:9092")
        conf = {"bootstrap.servers":kafka_uri}
        producer = Producer(conf)
        return producer


