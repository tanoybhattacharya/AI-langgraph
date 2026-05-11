from typing import List
from pydantic import BaseModel, Field
from dotenv import load_dotenv
load_dotenv()
from langchain.agents import AgentType, initialize_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

class Source(BaseModel):
    """Schema for a Source used by the agent."""

    url:str = Field(description="The URL of the source")

class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources."""

    answer: str = Field(description="The answer to the query")
    sources: List[Source] = Field(description="List of sources for the answer")

llm = ChatOpenAI(model="gpt-4-0613", temperature=0)
tools = [TavilySearch()]
agent = initialize_agent(tools, llm, agent=AgentType.OPENAI_MULTI_FUNCTIONS)


def main():
    print("Hello from langgraph!")
    result = agent.run("Search the weather in New York")
    print(result)


if __name__ == "__main__":
    main()
