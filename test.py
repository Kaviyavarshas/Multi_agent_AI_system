import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="google/gemini-2.5-flash",
    api_key=os.getenv("MULTI_AGENT_AI_SYSTEM"),
    base_url="https://openrouter.ai/api/v1",
    max_tokens=100,
)

response = llm.invoke("Say hello in one sentence.")
print(response.content)