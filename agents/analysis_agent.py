
from utils.config import client, MODEL_NAME


class AnalysisAgent:

    def analyze_papers(self, papers):

        if not papers:
            return "No research papers available for analysis."

        paper_details = ""

        for i, paper in enumerate(papers, 1):

            paper_details += f"""
Paper {i}
Title: {paper['title']}
Authors: {', '.join(paper['authors'])}
Abstract: {paper['abstract']}
"""

        prompt = f"""
You are an expert academic research analysis agent.

Analyse the following research papers:

{paper_details}

Provide:

1. A short summary of each paper.
2. Main contributions.
3. Research methods used, if stated.
4. Limitations mentioned or evident from the abstracts.
5. A comparison of the papers.
6. Overall findings.

Important:
- Use only the information provided.
- Do not invent experimental results or details.
- Clearly mention when information is unavailable.
- Keep the analysis structured and easy to understand.
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text


if __name__ == "__main__":

    from agents.search_agent import SearchAgent

    search_agent = SearchAgent()
    analysis_agent = AnalysisAgent()

    topic = input("Enter research topic: ")

    print("\nSearching research papers...")

    papers = search_agent.search_papers(topic)

    print(f"\nRetrieved {len(papers)} papers.")

    print("\nAnalysing research papers...")

    result = analysis_agent.analyze_papers(papers)

    print("\n===== RESEARCH ANALYSIS =====\n")

    print(result)
