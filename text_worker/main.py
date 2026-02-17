from mongo_connection import update_fild_in_mongo
from logic import cleaning_text
import json
from confluent_kafka import Consumer
import os


kafka_uri = os.getenv("KAFKA_URI","localhost:9092")
conf = {"bootstrap.servers":kafka_uri,"group.id":"text-team","auto.offset.reset": "earliest"}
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
        text = order["special_instructions"]
        text_res = cleaning_text(text)
        if text_res:
            update_fild_in_mongo(order["order_id"],"allergies_flaged",True)
            update_fild_in_mongo(order["order_id"],"cleaned_protocol",text_res)


except KeyboardInterrupt:
    print("\n🔴 Stopping consumer")

finally:
    consumer.close()