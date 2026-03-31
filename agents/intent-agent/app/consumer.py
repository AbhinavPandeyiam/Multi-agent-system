from messaging.kafka.consumer import consume_events
from app.service import process_intent

consume_events("intent_topic", process_intent)