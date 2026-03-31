from messaging.kafka.consumer import consume_events
from app.crew.crew_setup import run_crew

def process_event(event):
    result = run_crew(event)
    print(result)

consume_events("user_query", process_event)