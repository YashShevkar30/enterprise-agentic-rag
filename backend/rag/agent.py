import json
from typing import TypedDict, Annotated, Sequence
import operator
from langchain.prompts import PromptTemplate
from langgraph.graph import StateGraph, END
# from langchain_openai import ChatOpenAI

# Mock LLM for local testing without spending API credits
class MockLLM:
    def invoke(self, prompt):
        return type('obj', (object,), {'content': 'This is a synthesized response analyzing the enterprise dataset.'})()

class AgentState(TypedDict):
    messages: Annotated[Sequence[str], operator.add]
    query: str
    documents: list
    tool_used: str

def retrieve_tool(state: AgentState):
    """Retrieves relevant vectors from pgvector."""
    # Mocking pgvector retrieval
    print("Retrieving vectors for query:", state['query'])
    return {"documents": ["mock semantic context found in pdfs"], "tool_used": "retriever"}

def sql_data_tool(state: AgentState):
    """Queries structural enterprise database."""
    print("Querying tabular data for:", state['query'])
    return {"documents": ["mock tabular data insights"], "tool_used": "sql_agent"}

def decide_tool(state: AgentState):
    # Intent router: check if query contains tabular keywords
    query = state['query'].lower()
    if 'revenue' in query or 'chart' in query or 'sales' in query:
        return "sql_tool"
    return "retriever_tool"

def generate_response(state: AgentState):
    """Synthesizes final answer."""
    llm = MockLLM()
    response = llm.invoke(f"Context: {state['documents']}. Answer: {state['query']}")
    return {"messages": [response.content]}

# Define LangGraph Agent
workflow = StateGraph(AgentState)

workflow.add_node("retriever", retrieve_tool)
workflow.add_node("sql_data", sql_data_tool)
workflow.add_node("generate", generate_response)

workflow.add_conditional_edges(
    "generate",
    decide_tool,
    {
        "retriever_tool": "retriever",
        "sql_tool": "sql_data"
    }
)

# Start node to generate
workflow.set_entry_point("generate")
workflow.add_edge("retriever", "generate") # cycle back or END depending on complex flow
workflow.add_edge("sql_data", END)
workflow.add_edge("retriever", END)

# In real scenario, we use MessageGraph or advanced compile
app = workflow.compile()
