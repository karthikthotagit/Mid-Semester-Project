class WebSearchTool:
    def search(self, query, top_k=3):
        q = query.lower()
        if "rag" in q or "retrieval-augmented" in q or "retrieval augmented" in q or "agentic rag" in q or "multi-agent rag" in q:
            ret = [
                {
                    "title": "Retrieval-Augmented Generation (RAG) overview",
                    "snippet": "Combines retrieval (vector/text search) with LLM synthesis so models ground outputs on external knowledge."
                },
                {
                    "title": "Vector search and embeddings",
                    "snippet": "Semantic retrieval via embeddings and nearest-neighbor search enables relevant context retrieval for LLMs."
                },
                {
                    "title": "Multi-agent RAG orchestration",
                    "snippet": "Distributes retrieval across specialized agents (SQL, semantic, web, recommender) and merges results for synthesis."
                },
            ][:top_k]

            return ret
        if "transformer" in q or "large language" in q or "scaling" in q or "diffusion" in q:
            ret = [
                {
                    "title": "Transformer architecture (Vaswani et al., 2017)",
                    "snippet": "Introduces self-attention and multi-head attention for sequence modeling; foundation for many LLMs."
                },
                {
                    "title": "Scaling laws for neural language models",
                    "snippet": "Empirical relationships connecting model size, compute, and performance; informs model scaling strategies."
                },
                {
                    "title": "Optimization advances: Adam, LAMB, and large-batch techniques",
                    "snippet": "Optimizers and training recipes that improve stability and throughput when training large models."
                },
            ][:top_k]
            return ret
        ret = [{"title": f"Result {i+1}", "snippet": f"Snippet for '{query}' ({i+1})"} for i in range(top_k)]
        return ret

class CalculatorTool:
    def add(self, *numbers):
        summ = sum(numbers)
        return summ
