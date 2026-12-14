
from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.research_planner import ResearchPlannerAgent
from agents.search_agent import SearchAgent
from agents.analysis_agent import AnalysisAgent
from agents.research_gap_agent import ResearchGapAgent
from agents.verification_agent import VerificationAgent
from agents.report_writer import ReportWriterAgent


class ResearchState(TypedDict, total=False):

    topic: str
    research_plan: str
    papers: list
    analysis: str
    research_gaps: str
    verification: list
    report: str


def plan_node(state: ResearchState):

    agent = ResearchPlannerAgent()

    result = agent.plan_research(state["topic"])

    print("\nResearch planning completed.")

    return {"research_plan": result}


def search_node(state: ResearchState):

    agent = SearchAgent()

    papers = agent.search_papers(state["topic"])

    print(f"\nRetrieved {len(papers)} research papers.")

    return {"papers": papers}


def analysis_node(state: ResearchState):

    agent = AnalysisAgent()

    result = agent.analyze_papers(state.get("papers", []))

    print("\nPaper analysis completed.")

    return {"analysis": result}


def gap_node(state: ResearchState):

    agent = ResearchGapAgent()

    result = agent.identify_gaps(state.get("analysis", ""))

    print("\nResearch gap identification completed.")

    return {"research_gaps": result}


def verification_node(state: ResearchState):

    agent = VerificationAgent()

    result = agent.verify_papers(state.get("papers", []))

    print("\nSource verification completed.")

    return {"verification": result}


def report_node(state: ResearchState):

    agent = ReportWriterAgent()

    result = agent.generate_report(
        state["topic"],
        state.get("research_plan", ""),
        state.get("papers", []),
        state.get("analysis", ""),
        state.get("research_gaps", ""),
        state.get("verification", [])
    )

    print("\nResearch report generated.")

    return {"report": result}


def build_workflow():

    workflow = StateGraph(ResearchState)

    workflow.add_node("planner", plan_node)
    workflow.add_node("search", search_node)
    workflow.add_node("analysis", analysis_node)
    workflow.add_node("gap", gap_node)
    workflow.add_node("verification", verification_node)
    workflow.add_node("report", report_node)

    workflow.set_entry_point("planner")

    workflow.add_edge("planner", "search")
    workflow.add_edge("search", "analysis")
    workflow.add_edge("analysis", "gap")
    workflow.add_edge("gap", "verification")
    workflow.add_edge("verification", "report")
    workflow.add_edge("report", END)

    return workflow.compile()


if __name__ == "__main__":

    app = build_workflow()

    topic = input("Enter research topic: ")

    initial_state = {
        "topic": topic
    }

    print("\n===== RESEARCHMATE WORKFLOW STARTED =====")

    result = app.invoke(initial_state)

    print("\n===== FINAL RESEARCH REPORT =====\n")

    print(result["report"])

    with open(
        "outputs/research_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(result["report"])

    print("\nReport saved successfully!")
