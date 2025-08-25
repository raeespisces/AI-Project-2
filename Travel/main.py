import os
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI,OpenAIChatCompletionsModel
from agents.run import RunConfig
from travel_tools import get_flights, suggest_hotels

load_dotenv()
client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash-exp",
    openai_client=client
)
config = RunConfig(
    model=model,
    tracing_disabled=True)

destination_agent = Agent(
    name= "DestinationAgent",
    instructions= "you recommend travel destinations based on the user's mood.",
    model=model,
)

booking_agent = Agent(
    name= "BookingAgent",   
    instructions= "you give flight and hotel information using tools.",
    model=model,
    tools=[get_flights, suggest_hotels],
)

explor_agent = Agent(
    name= "ExplorAgent",
    instructions= "you explore the user's mood and recommend travel destinations.",
    model=model,
)

def main():
    print("\U0001F30D AI Travel Designer\n")
    mood = input(" What is your mood (relaxing/adventure/etc)? ")     

    result1 = Runner.run_sync(destination_agent, mood, run_config=config)
    dest = result1.final_output.strip()
    print("\nDestination Suggested:", dest)
    

    result2 = Runner.run_sync(booking_agent, dest, run_config=config)
    print("\nBooking info:", result2.final_output)

    result3 = Runner.run_sync(explor_agent, dest, run_config=config)
    print("\nExploration tips:", result3.final_output)

if __name__ == "__main__":
    main()

    