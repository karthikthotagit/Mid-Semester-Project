from typing import List

class Agent:
    def __init__(self, name: str, tools: dict = None):
        self.name = name
        self.tools = tools or {}
        self.memory: List[str] = []

    def log(self, msg: str):
        self.memory.append(msg)

    def respond(self, prompt: str):
        self.log(f"Prompt: {prompt}")
        stri = f"{self.name} processed: {prompt}"
        return stri


class ResearchAgent(Agent):
    def research(self, query: str, top_k: int = 3):
        search = self.tools.get("search")
        if not search:
            result = [f"No search tool available for '{query}'"]
            self.log(str(result))
            return result
        results = search.search(query, top_k=top_k)
        self.log(f"Research '{query}' -> {len(results)} results")
        return results


class SummarizerAgent(Agent):
    def summarize(self, items):
        lines = []
        for it in items:
            title = it.get("title") if isinstance(it, dict) else str(it)
            snippet = it.get("snippet", "") if isinstance(it, dict) else ""
            lines.append(f"- {title}: {snippet}")
        summary = "\n".join(lines)
        self.log(f"Summarized {len(items)} items")
        stri = f"Summary by {self.name}:\n{summary}"
        return stri


class CoordinatorAgent(Agent):
    def __init__(self, name: str, tools: dict = None):
        super().__init__(name, tools=tools)

    def run_multistage(self, request: str):
        researcher = ResearchAgent("Researcher", tools=self.tools)
        summarizer = SummarizerAgent("Summarizer", tools=self.tools)

        research_results = researcher.research(request, top_k=3)
        summary = summarizer.summarize(research_results)

        calc = self.tools.get("calc")
        cost_note = "no cost tool"
        if calc:
            costs = [25, 17, 0]  
            total = calc.add(*costs)
            cost_note = f"Estimated total cost: ${total} (sample)"

        self.log(f"Completed multi-stage for '{request}'")
        coord = {
            "request": request,
            "research": research_results,
            "summary": summary,
            "cost": cost_note,
        }
        return coord
