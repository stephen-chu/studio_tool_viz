"""
Tool node decomposition demo for LangGraph Studio.

Exports two graphs:
- graph_standard: Single "tools" node
- graph_demo: Individual tool nodes visible in graph
"""
from typing import Annotated
from typing_extensions import TypedDict
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

# State just holds the conversation messages
class State(TypedDict):
    messages: Annotated[list, add_messages]

# Define some example tools
@tool
def search(query: str) -> str:
    """Search the web."""
    return f"Results for '{query}'"

@tool
def weather(city: str) -> str:
    """Get weather."""
    return f"Weather in {city}: 72°F"

@tool
def calculator(expr: str) -> str:
    """Calculate math."""
    return f"{expr} = {eval(expr, {'__builtins__': {}})}"

TOOLS = [search, weather, calculator]

# Agent node: call LLM with tools bound
def agent(state, config):
    llm = ChatOpenAI(model="gpt-4o-mini")
    llm_with_tools = llm.bind_tools(TOOLS)
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

# --- Standard mode: single tools node ---
def build_standard():
    g = StateGraph(State)
    g.add_node("agent", agent)
    g.add_node("tools", ToolNode(TOOLS))
    g.add_edge(START, "agent")
    g.add_edge("tools", "agent")
    g.add_conditional_edges("agent", tools_condition)
    return g.compile()

# --- Demo mode: individual tool nodes ---
def build_demo():
    g = StateGraph(State)
    g.add_node("agent", agent)

    # Add each tool as its own visible node
    for t in TOOLS:
        g.add_node(f"{t.name}_tool", ToolNode([t]))
        g.add_edge(f"{t.name}_tool", "agent")

    # Custom routing needed here because we have multiple tool nodes.
    # Standard tools_condition just returns "tools" or END - but we need
    # to route to the specific node: "search" → "search_tool", etc.
    def route(state):
        last_message = state["messages"][-1]
        tool_calls = getattr(last_message, "tool_calls", None)

        if not tool_calls:
            return [END]

        # Route to the specific tool node(s) the LLM called
        return [f"{call['name']}_tool" for call in tool_calls]

    g.add_edge(START, "agent")
    g.add_conditional_edges("agent", route, [f"{t.name}_tool" for t in TOOLS] + [END])
    return g.compile()

# Export both graphs - select in Studio UI
graph_standard = build_standard()
graph_demo = build_demo()
