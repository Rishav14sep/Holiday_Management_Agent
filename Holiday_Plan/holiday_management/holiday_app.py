import os 
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat 
from autogen_agentchat.conditions import TextMentionTermination

 
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = "gpt-4o"

model_client = OpenAIChatCompletionClient(
    model= MODEL_NAME,
    openai_api_key= OPENAI_API_KEY
    
)



researcher_agent = AssistantAgent(
    name="Holidaya_Researcher",
    description="A Holiday researcher agent that helps users research about their holiday destinations.",
    model_client=model_client,
    system_message="You are a Holiday researcher agent. Your task is to help users research about their holiday destinations by providing information about attractions, local culture, and travel tips."
)
planner_agent = AssistantAgent(
    name="Holiday_Planner",
    description="A Holiday planner agent that helps users plan their trips.",
    model_client=model_client,
    system_message="You are a Holiday planner agent. Your task is to help users plan their trips by providing information about destinations, itineraries, and travel tips."
)



def get_termination_condition():
    """
    Get the termination condition for the agent.
    """
    TERMINATION_WORD = "stop"
    text_mention_termination = TextMentionTermination(TERMINATION_WORD)
    return text_mention_termination




team = RoundRobinGroupChat(
    participants=[planner_agent,researcher_agent],
    termination_condition=get_termination_condition()
)


 