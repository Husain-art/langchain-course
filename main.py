from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import AzureChatOpenAI
from langchain_ollama import ChatOllama

# from langchain_azure import AzureChatOpenAI 

import os
load_dotenv()

def main():
    print("Hello from langchain-course!")
    information = """
    Elon Reeve Musk (/ˈiːlɒn/ ⓘ EE-lon; born June 28, 1971) is a businessman and former public official who is the CEO and largest shareholder of Tesla and SpaceX. Musk has been the wealthiest person in the world since 2025, and became the first and only trillionaire in terms of US dollars in June 2026; as of July 8, 2026, Forbes estimates his net worth to be US$916 billion.
    """

    summary_Template = """
    given the information {information} about person, I want to create
    1) a summary of the person in one sentence
    2) a list of 3 key points about the person
    """

    prompt_Template = PromptTemplate(
        input_variables=["information"],
        template=summary_Template
    )

    # llm = AzureChatOpenAI(
    #     azure_deployment=os.environ.get("AZURE_DEPLOYMENT_NAME"),
    #     # model_name=os.environ.get("AZURE_MODEL_NAME"),
    #     api_version=os.environ.get("AZURE_OPENAI_API_VERSION"),
    #     azure_endpoint=os.environ.get("AZURE_OPENAI_API_BASE"),
    #     api_key=os.environ.get("AZURE_OPENAI_API_KEY"),
    #     temperature=0.7,
    #     max_tokens=500
    # )

    llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain = prompt_Template | llm

    result = chain.invoke(input={"information": information});
    print(result.content)

if __name__ == "__main__":
    main()
