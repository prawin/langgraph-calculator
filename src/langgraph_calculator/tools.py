from langchain_core.tools import tool
from langgraph_calculator.operations import add, subtract

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return add(a, b)

@tool
def subtract_numbers(a: int, b: int) -> int:
    """Subtract two numbers."""
    return subtract(a, b)

