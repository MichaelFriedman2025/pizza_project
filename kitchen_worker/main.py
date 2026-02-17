from mongo_connection import mongo_connection
from redis_connection import delete_key
import json
from confluent_kafka import Consumer
import os
import time

coll = mongo_connection()

kafka_uri = os.getenv("KAFKA_URI","localhost:9092")
conf = {"bootstrap.servers":kafka_uri,"group.id":"kitchen-team","auto.offset.reset": "earliest"}
consumer = Consumer(conf)

topic_name = os.getenv("TOPIC_NAME","pizza-orders")
consumer.subscribe([topic_name])

print("🟢 Consumer is running and subscribed to pizza-orders topic")

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print("❌ Error:", msg.error())
            continue

        value = msg.value().decode("utf-8")
        order = json.loads(value)
        time.sleep(15)
        coll.update_one({"order_id": order['order_id']},{"$set": {"status": "DELIVERED"}})
        delete_key(order["order_id"])
        
except KeyboardInterrupt:
    print("\n🔴 Stopping consumer")

finally:
    consumer.close()