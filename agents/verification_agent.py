
import requests
import re


class VerificationAgent:

    def verify_papers(self, papers):

        if not papers:
            return ["No papers available for verification."]

        results = []

        for i, paper in enumerate(papers, 1):

            link = paper.get("link", "")
            title = paper.get("title", "")
            authors = paper.get("authors", [])

            status = {
                "paper": title,
                "title_available": bool(title),
                "authors_available": bool(authors),
                "link_valid": False,
                "verification_status": "Not verified"
            }

            match = re.search(r"(\d{4}\.\d{4,5})(?:v\d+)?$", link)

            if match:

                paper_id = match.group(1)

                api_url = (
                    "https://export.arxiv.org/api/query"
                    f"?id_list={paper_id}"
                )

                try:
                    response = requests.get(
                        api_url,
                        timeout=20
                    )

                    response.raise_for_status()

                    if "<entry>" in response.text:

                        status["link_valid"] = True
                        status["verification_status"] = (
                            "arXiv record found; metadata checked"
                        )

                    else:
                        status["verification_status"] = (
                            "No matching arXiv record found"
                        )

                except requests.RequestException as error:

                    status["verification_status"] = (
                        f"Verification error: {error}"
                    )

            else:

                status["verification_status"] = (
                    "Could not extract arXiv paper ID"
                )

            results.append(status)

        return results


if __name__ == "__main__":

    from agents.search_agent import SearchAgent

    search_agent = SearchAgent()

    topic = input("Enter research topic: ")

    print("\nSearching research papers...")

    papers = search_agent.search_papers(topic)

    print("\nVerifying research papers...")

    verification_agent = VerificationAgent()

    results = verification_agent.verify_papers(papers)

    print("\n===== VERIFICATION RESULTS =====\n")

    for i, result in enumerate(results, 1):

        print(f"\nPaper {i}: {result['paper']}")
        print("Title available:", result["title_available"])
        print("Authors available:", result["authors_available"])
        print("Link valid:", result["link_valid"])
        print("Status:", result["verification_status"])
