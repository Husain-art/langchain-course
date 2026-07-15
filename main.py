import os

from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import AzureChatOpenAI

from tavily import TavilyClient

tavily= TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that search on internet
    query: Query to search for
    return: searh result
    """

    # Placeholder for search functionality
    print(f"Query result{query}")
    return tavily.search(query=query)

llm = AzureChatOpenAI(
        azure_deployment=os.environ.get("AZURE_DEPLOYMENT_NAME"),
        # model_name=os.environ.get("AZURE_MODEL_NAME"),
        api_version=os.environ.get("AZURE_OPENAI_API_VERSION"),
        azure_endpoint=os.environ.get("AZURE_OPENAI_API_BASE"),
        api_key=os.environ.get("AZURE_OPENAI_API_KEY"),
        temperature=0.7,
        max_tokens=500
    )

tools = [search]

agent = create_agent(model=llm, tools=tools, system_prompt="You are the search agent")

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
