from db_connection import Connectiones
import json
import os
from schemas import Order


class DataProsesor:

    @staticmethod
    async def recive_and_validate_json_file(file) -> list: 
        content = await file.read()
        data = json.loads(content)
        for row in data:
            try:
                Order(**row)
                row["status"] = "PREPARING"
            except Exception:
                continue
        return data
    
    @staticmethod
    def insert_data(data):
        collection = Connectiones.mongo_connection()
        collection.insert_many(data)
        for order in data:
            order.pop("_id",None)
    
    @staticmethod
    def produce_data(data:list):
        topic_name = os.getenv("TOPIC_NAME","pizza-orders")
        producer = Connectiones.kafka_producer_connection()
        for doc in data:
            producer.produce(topic=topic_name,value=json.dumps(doc).encode('utf-8'))
        producer.flush()

    @staticmethod
    def checks_if_it_is_in_redis(order_id:str):
        r = Connectiones.redis_connection()
        res = r.get(order_id)
        if res:
            return json.loads(res)
        return None
    
    @staticmethod
    def get_data_from_mongo(order_id:str):
        coll = Connectiones.mongo_connection()
        res = coll.find({"order_id":order_id},{"_id":0})
        return list(res)
    
    @staticmethod
    def save_data_to_redis(data):
        r = Connectiones.redis_connection()
        r.set(data[0]["order_id"],json.dumps(data))