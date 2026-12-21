from langgraph_calculator.agent_graph import agent_graph

def main() -> None:
  user_request = input("Enter your request: ")
  result = agent_graph.invoke({"messages": [{"role": "user", "content": user_request}]})
  print(result["messages"][-1].text)