import os
import sys

script_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.abspath(os.path.join(script_dir, ".."))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from agentic_rag_demo.tools import WebSearchTool, CalculatorTool
from agentic_rag_demo.agents import CoordinatorAgent


def demo():
    tools = {
        "search": WebSearchTool(),
        "calc": CalculatorTool(),
    }

    coord = CoordinatorAgent("Coordinator", tools=tools)

    request = "What is Agentic Retrieval-Augmented Generation (Agentic RAG) and how do multi-agent RAG systems work?"
    result = coord.run_multistage(request)

    print("Request:", result["request"])
    print("\nResearch results:")
    for r in result["research"]:
        print(f" - {r['title']}: {r['snippet']}")

    print("\nSummary:")
    print(result["summary"])

    print("\nCost note:", result.get("cost", "no cost available"))


if __name__ == "__main__":
    demo()
