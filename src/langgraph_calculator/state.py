from typing import TypedDict, Literal


class CalculatorState(TypedDict): 
    """Represents the state of the calculator."""
    a: int
    b: int
    operation: Literal["add", "subtract"]


class CalculatorState(CalculatorState, total=False):
    result: int