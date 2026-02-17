from redis import Redis    
import os

def redis_connection():
    host = os.getenv("REDIS_HOST","localhost")
    r = Redis(host= host,decode_responses = True)
    return r

def delete_key(order_id):
    r = redis_connection()
    r.delete(order_id)
