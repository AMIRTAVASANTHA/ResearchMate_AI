
from utils.config import client, MODEL_NAME


class ResearchPlannerAgent:

    def plan_research(self, topic):

        prompt = f"""
        You are an expert research planning agent.

        Analyse this research topic:
        {topic}

        Generate:
        1. Main research objective
        2. Five research questions
        3. Important subtopics
        4. Relevant search keywords
        5. Suggested research approach

        Provide a clear, structured response.
        """

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text


if __name__ == "__main__":

    agent = ResearchPlannerAgent()

    topic = input("Enter your research topic: ")

    result = agent.plan_research(topic)

    print("\n===== RESEARCH PLAN =====\n")
    print(result)
