
from utils.config import client, MODEL_NAME


class ResearchGapAgent:

    def identify_gaps(self, analysis):

        if not analysis:
            return "No research analysis available."

        prompt = f"""
You are an academic research gap identification agent.

Study the following research analysis:

{analysis}

Identify:

1. Common limitations across the papers.
2. Areas that need further investigation.
3. Potential research gaps.
4. Three possible future research directions.
5. A possible research problem statement.

Important:
- Base your suggestions only on the supplied analysis.
- Do not present assumptions as proven facts.
- Clearly label potential gaps as suggestions requiring further literature review.
- Do not invent research findings.
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text


if __name__ == "__main__":

    from agents.search_agent import SearchAgent
    from agents.analysis_agent import AnalysisAgent

    topic = input("Enter research topic: ")

    print("\nSearching research papers...")

    search_agent = SearchAgent()
    papers = search_agent.search_papers(topic)

    print(f"\nRetrieved {len(papers)} papers.")

    print("\nAnalysing papers...")

    analysis_agent = AnalysisAgent()
    analysis = analysis_agent.analyze_papers(papers)

    print("\nIdentifying research gaps...")

    gap_agent = ResearchGapAgent()
    gaps = gap_agent.identify_gaps(analysis)

    print("\n===== RESEARCH GAPS =====\n")
    print(gaps)
