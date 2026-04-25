from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.1-pro-preview")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from the langchain")
    result = agent.invoke({
        "messages": HumanMessage(content="search for 3 jobs on LinkedIn for AI role which has requirement for 0-1 year as experience level in India which pays more than 50 LPA")
    })
    print(result)
    
    
if __name__ == "__main__":
    main()