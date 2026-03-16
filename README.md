# Agentic RAG Multi-Agent Demo

This project shows a multi-agent system based on ideas from the paper "Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG".
https://arxiv.org/pdf/2501.09136v1

The system shows a multi-agent RAG workflow where the agents collaborate to get a user request.

Agents:
- CoordinatorAgent
- ResearchAgent
- SummarizerAgent

Tools:
- WebSearchTool
- CalculatorTool

How to run:
python src/agentic_rag_demo/main.py