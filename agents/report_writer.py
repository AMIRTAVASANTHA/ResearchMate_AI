
from utils.config import client, MODEL_NAME


class ReportWriterAgent:

    def generate_report(
        self,
        topic,
        research_plan,
        papers,
        analysis,
        research_gaps,
        verification
    ):

        if not papers:
            return "No research papers available. Report cannot be generated."

        paper_details = ""

        for i, paper in enumerate(papers, 1):

            paper_details += f"""
Paper {i}
Title: {paper.get('title', 'Unavailable')}
Authors: {', '.join(paper.get('authors', []))}
Abstract: {paper.get('abstract', 'Unavailable')}
Source: {paper.get('link', 'Unavailable')}
"""

        verification_details = ""

        for i, result in enumerate(verification, 1):

            verification_details += f"""
Paper {i}
Title: {result.get('paper', 'Unavailable')}
Verification status: {result.get('verification_status', 'Unavailable')}
"""

        prompt = f"""
You are an academic scientific research report writing agent.

Generate a structured research report on:

{topic}

RESEARCH PLAN:
{research_plan}

RESEARCH PAPERS:
{paper_details}

PAPER ANALYSIS:
{analysis}

POTENTIAL RESEARCH GAPS:
{research_gaps}

SOURCE VERIFICATION:
{verification_details}

Use the following report structure:

1. Title
2. Abstract
3. Introduction
4. Research Objectives
5. Research Questions
6. Literature Review
7. Comparative Analysis
8. Potential Research Gaps
9. Future Research Directions
10. Conclusion
11. References

Important instructions:

- Use only the supplied information.
- Do not invent authors, paper titles, results or citations.
- Include the original source links in the references.
- Clearly distinguish potential research gaps from established findings.
- Mention when information is unavailable.
- Write in a formal academic style.
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text


if __name__ == "__main__":

    from agents.search_agent import SearchAgent
    from agents.research_planner import ResearchPlannerAgent
    from agents.analysis_agent import AnalysisAgent
    from agents.research_gap_agent import ResearchGapAgent
    from agents.verification_agent import VerificationAgent

    topic = input("Enter research topic: ")

    print("\n1. Creating research plan...")
    planner = ResearchPlannerAgent()
    plan = planner.plan_research(topic)

    print("\n2. Searching research papers...")
    searcher = SearchAgent()
    papers = searcher.search_papers(topic)

    print(f"Retrieved {len(papers)} papers.")

    print("\n3. Analysing papers...")
    analyzer = AnalysisAgent()
    analysis = analyzer.analyze_papers(papers)

    print("\n4. Identifying research gaps...")
    gap_agent = ResearchGapAgent()
    gaps = gap_agent.identify_gaps(analysis)

    print("\n5. Verifying sources...")
    verifier = VerificationAgent()
    verification = verifier.verify_papers(papers)

    print("\n6. Generating research report...")

    writer = ReportWriterAgent()

    report = writer.generate_report(
        topic,
        plan,
        papers,
        analysis,
        gaps,
        verification
    )

    print("\n===== RESEARCH REPORT =====\n")
    print(report)

    with open(
        "outputs/research_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(report)

    print("\nReport saved to outputs/research_report.txt")
