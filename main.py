import os

from dotenv import load_dotenv
load_dotenv()

from typing import List
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import AzureChatOpenAI
from langchain_tavily import TavilySearch

class Source (BaseModel):
    """Schema for sources used by the agent"""
    url:str = Field(description="URL for the sources")

class AgentResponse(BaseModel):
    """Schema for Agent answer and Sources used by agent"""
    answer:str = Field(description="Contain agent answer")
    Sources:list[Source]= Field(description="contains list of url used by agent", default_factory=list)




llm = AzureChatOpenAI(
        azure_deployment=os.environ.get("AZURE_DEPLOYMENT_NAME"),
        # model_name=os.environ.get("AZURE_MODEL_NAME"),
        api_version=os.environ.get("AZURE_OPENAI_API_VERSION"),
        azure_endpoint=os.environ.get("AZURE_OPENAI_API_BASE"),
        api_key=os.environ.get("AZURE_OPENAI_API_KEY"),
        temperature=0.7,
        max_tokens=500
    )

tools = [TavilySearch()]

agent = create_agent(model=llm, tools=tools, system_prompt="You are the search agent", response_format=AgentResponse)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({
        "messages": [
            HumanMessage(content="Search for the the three job posting for AI Engineer with python langchain near Indore MP India")
        ]
        })
    print(result)

if __name__ == "__main__":
    main()
