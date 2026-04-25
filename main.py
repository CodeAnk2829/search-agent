from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

def search(query: str) -> str: 
    """
    Tool that searches over internet
    Args: 
        query: The query to search for
    Returns: 
        The search result
    """
    
    print(f"Searching for {query}")
    return "Tokyo weather is sunny"
def main():
    print("Hello from the langchain")