
import streamlit as st
import os

from workflow.graph import build_workflow


st.set_page_config(
    page_title="ResearchMate AI",
    page_icon="📚",
    layout="wide"
)


st.title("📚 ResearchMate AI")
st.subheader(
    "LLM-Powered Multi-Agent Research Automation System"
)

st.write(
    "Generate research plans, discover academic papers, "
    "analyse literature, identify research gaps, verify sources, "
    "and generate structured research reports."
)


st.divider()


topic = st.text_input(
    "Enter your research topic",
    placeholder="Example: Machine Learning-Based Recommendation Systems"
)


if st.button("🚀 Start Research", type="primary"):

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        try:

            with st.spinner(
                "ResearchMate agents are working..."
            ):

                workflow = build_workflow()

                result = workflow.invoke({
                    "topic": topic
                })

            st.success("Research completed successfully!")

            st.divider()

            st.header("1. Research Plan")

            st.markdown(
                result.get("research_plan", "Not available")
            )

            st.divider()

            st.header("2. Retrieved Research Papers")

            papers = result.get("papers", [])

            for i, paper in enumerate(papers, 1):

                with st.expander(
                    f"Paper {i}: {paper['title']}"
                ):

                    st.write("**Authors:**")
                    st.write(", ".join(paper["authors"]))

                    st.write("**Abstract:**")
                    st.write(paper["abstract"])

                    st.write("**Source:**")
                    st.markdown(paper["link"])

            st.divider()

            st.header("3. Research Analysis")

            st.markdown(
                result.get("analysis", "Not available")
            )

            st.divider()

            st.header("4. Research Gap Identification")

            st.markdown(
                result.get("research_gaps", "Not available")
            )

            st.divider()

            st.header("5. Source Verification")

            for i, item in enumerate(
                result.get("verification", []), 1
            ):

                st.write(f"**Paper {i}: {item['paper']}**")

                st.write(
                    "Status:",
                    item["verification_status"]
                )

                st.write(
                    "Link valid:",
                    item["link_valid"]
                )

            st.divider()

            st.header("6. Final Research Report")

            report = result.get("report", "")

            st.markdown(report)

            os.makedirs("outputs", exist_ok=True)

            report_path = "outputs/research_report.txt"

            with open(
                report_path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(report)

            st.download_button(
                label="📥 Download Research Report",
                data=report,
                file_name="ResearchMate_Report.txt",
                mime="text/plain"
            )

            st.success(
                "Research report generated and saved!"
            )

        except Exception as error:

            st.error(
                f"An error occurred: {error}"
            )


st.divider()

st.caption(
    "ResearchMate AI | Multi-Agent Research Automation"
)
