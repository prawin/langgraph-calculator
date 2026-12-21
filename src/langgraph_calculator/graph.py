from langgraph_calculator.operations import add, subtract
from langgraph_calculator.state import CalculatorState
from langgraph.graph import END, StateGraph, START
from typing import Literal

def addition_node(state: CalculatorState) -> dict[str, int]:
    """Perform addition operation on the calculator state."""
    return {"result": add(state["a"], state["b"])}

def subtraction_node(state: CalculatorState) -> dict[str, int]:
    """Perform subtraction operation on the calculator state."""
    return {"result": subtract(state["a"], state["b"])}


def route_operation(state: CalculatorState) -> Literal["addition", "subtraction"]:
    if state["operation"] == "add":
        return "addition"
    elif state["operation"] == "subtract":
        return "subtraction"
    raise ValueError(f"Unsupported operation: {state['operation']}")

builder = StateGraph(CalculatorState)
builder.add_node("addition", addition_node)
builder.add_node("subtraction", subtraction_node)
builder.add_conditional_edges(
    START,
    route_operation,
    {
        "addition": "addition",
        "subtraction": "subtraction",
    },
)
builder.add_edge("addition", END)
builder.add_edge("subtraction", END)
graph = builder.compile()
