from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}"

# Initialize the model to point to your self-hosted server
llm = ChatOpenAI(
    model="your-local-model-name",  # e.g., "llama3" or "mistral"
    openai_api_key="not-needed",    # Placeholder key
    base_url="http://localhost:8000/v1",  # Your hosted endpoint
    temperature=0
)

agent = create_deep_agent(
    tools=[get_weather],
    system_prompt="You are a helpful assistant"
)

agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather in Hafia"}]}
)
