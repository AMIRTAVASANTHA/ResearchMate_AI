
import requests
import xml.etree.ElementTree as ET


class SearchAgent:

    def search_papers(self, topic):

        url = "https://export.arxiv.org/api/query"

        query = (
            'all:"recommendation systems" '
            'OR all:"recommender systems" '
            'OR all:"collaborative filtering"'
        )

        if "recommendation" not in topic.lower():
            query = f"all:{topic}"

        params = {
            "search_query": query,
            "start": 0,
            "max_results": 10,
            "sortBy": "relevance"
        }

        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        root = ET.fromstring(response.text)

        namespace = {
            "atom": "http://www.w3.org/2005/Atom"
        }

        papers = []

        for entry in root.findall("atom:entry", namespace):

            paper = {
                "title": entry.findtext(
                    "atom:title",
                    namespaces=namespace
                ).strip(),

                "authors": [
                    author.findtext(
                        "atom:name",
                        namespaces=namespace
                    )
                    for author in entry.findall(
                        "atom:author",
                        namespace
                    )
                ],

                "abstract": entry.findtext(
                    "atom:summary",
                    namespaces=namespace
                ).strip(),

                "link": entry.findtext(
                    "atom:id",
                    namespaces=namespace
                )
            }

            papers.append(paper)

        return papers


if __name__ == "__main__":

    agent = SearchAgent()

    topic = input("Enter research topic: ")

    results = agent.search_papers(topic)

    print("\n===== RESEARCH PAPERS =====\n")

    for i, paper in enumerate(results, 1):

        print(f"\nPaper {i}: {paper['title']}")
        print("Authors:", ", ".join(paper["authors"]))
        print("Abstract:", paper["abstract"])
        print("Link:", paper["link"])
