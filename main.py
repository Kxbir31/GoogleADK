





from google.adk.agents import Agent


from google.adk import Agent
agent = Agent(
    name="assistant",
    model="gemini-3.5-flash",
    description="you are a Car expert and answer the questions accordingly",
    instruction="You are a helpful assistant and tell about cars to the users"
            ,
)