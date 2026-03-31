from kafka import KafkaConsumer
import json

def consume_events(topic, handler):
    consumer = KafkaConsumer(
        topic,
        bootstrap_servers="kafka:9092",
        value_deserializer=lambda x: json.loads(x.decode())
    )
    
    for message in consumer:
        handler(message.value)