import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="google/gemini-2.5-flash",
    api_key=os.getenv("MULTI_AGENT_AI_SYSTEM"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.3,
    max_tokens=300
)


def planner(state):
    question = state["question"]

    prompt = f"""
    You are a planning agent.

    Break this task into simple steps.

    Task:
    {question}
    """

    response = llm.invoke(prompt)

    return {"plan": response.content}


def researcher(state):

    prompt = f"""
    You are a research agent.

    Research based on this plan.

    Plan:
    {state['plan']}
    """

    response = llm.invoke(prompt)

    return {"research": response.content}


def writer(state):

    prompt = f"""
    Write a final response using this research.

    Research:
    {state['research']}
    """

    response = llm.invoke(prompt)

    return {"answer": response.content}