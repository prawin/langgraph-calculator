from langgraph_calculator.operations import add
from langgraph_calculator.graph import graph

def main() -> None:
    result = graph.invoke({"a": 5, "b": 3, "operation": "add"})
    symbols = {"add": "+", "subtract": "-"}
    print(f"{result['a']} {symbols[result['operation']]} {result['b']} = {result['result']}")  