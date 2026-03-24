from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}"

# Initialize the model to point to your self-hosted server
llm = ChatOpenAI(
    model="gpt-oss-20b",  # e.g., "llama3" or "mistral"
    openai_api_key="not-needed",    # Placeholder key
    base_url="http://afc484d866d7843fa94860d25e3baeb8-2068025677.us-east-2.elb.amazonaws.com/demo-llm/gpt-oss-20b/v1",  # Your hosted endpoint
    temperature=0
)

agent = create_deep_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="You are a helpful assistant"
)

response = agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather in Hafia"}]}
)

print(response)