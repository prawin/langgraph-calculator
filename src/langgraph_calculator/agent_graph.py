from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import AIMessage, AnyMessage, ToolMessage
from langchain_core.messages import HumanMessage


from langgraph_calculator.agent_state import AgentState
from langgraph_calculator.llm import get_model
from langgraph_calculator.tools import add_numbers, subtract_numbers  
from typing import Literal

tools = [add_numbers, subtract_numbers]

model_with_tools = get_model().bind_tools(tools)


def call_model(state: AgentState) -> dict[str, AnyMessage]:
    """Call the model with the given state and return the response."""
    response = model_with_tools.invoke(state["messages"])
    return {"messages": [response]}


def route_after_model(state: AgentState) -> Literal["tools", "done", "retry", "reject"]:
      """Route the next step based on the model's response."""
      last_message = state["messages"][-1]
      if getattr(last_message, "tool_calls", []):
          return "tools"

      if any(isinstance(m, ToolMessage) for m in state["messages"]):
          return "done"

      if state.get("retry_count", 0) < 1:
          return "retry"

      return "reject"


def retry_without_tool(state: AgentState) -> dict:
    return {
        "messages": [
            HumanMessage(
                content=(
                    "You answered without using a calculator tool. "
                    "Call the appropriate available tool to perform the calculation."
                )
            )
        ],
        "retry_count": state.get("retry_count", 0) + 1,
    }

def reject_without_tool(state: AgentState) -> dict:
    return {
        "messages": [
            AIMessage(
                content=(
                    "I can't provide this calculation because I couldn't "
                    "use an available calculator tool."
                )
            )
        ]
    }

builder = StateGraph(AgentState)
builder.add_node("call_model", call_model)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "call_model")
builder.add_conditional_edges(
    "call_model",route_after_model,{"tools":"tools","done": END,"retry": "retry", "reject": "reject"})

builder.add_edge("tools", "call_model")  
builder.add_node("retry", retry_without_tool)
builder.add_node("reject", reject_without_tool)
builder.add_edge("retry", "call_model")
builder.add_edge("reject", END)
agent_graph = builder.compile()