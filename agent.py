from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_groq import ChatGroq
from tools import load_data

def get_agent(csv_path, api_key):
    """
    Initializes the LangChain Pandas Agent using Groq.
    """
    
    df = load_data(csv_path)
    
    
    llm = ChatGroq(
        groq_api_key=api_key,
        model_name="llama-3.3-70b-versatile", 
        temperature=0
    )
    
    
    agent = create_pandas_dataframe_agent(
        llm,
        df,
        verbose=True,
        agent_type="tool-calling",
        allow_dangerous_code=True
    )
    
    return agent