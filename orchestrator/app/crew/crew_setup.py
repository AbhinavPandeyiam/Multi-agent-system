from crewai import Crew
from .agents import intent_agent, decision_agent
from .tasks import intent_task, decision_task

def run_crew(input_data):
    crew = Crew(
        agents=[intent_agent, decision_agent],
        tasks=[intent_task, decision_task],
        verbose=True
    )
    return crew.kickoff(inputs=input_data)