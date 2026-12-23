import streamlit as st
from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain,
)

# ====================================
# PAGE CONFIG
# ====================================
st.set_page_config(
    page_title="Multi-Agent Research Pipeline",
    page_icon="🔬",
    layout="wide",
)

# ====================================
# SIDEBAR
# ====================================
with st.sidebar:
    st.header("🔬 Research Pipeline")
    st.caption("Powered by Google Gemini + LangChain LCEL + Tavily + BeautifulSoup")

    st.divider()
    st.subheader("Pipeline Architecture")
    st.markdown(
        """
        1. **Search Agent** — Finds recent web sources via Tavily
        2. **Reader Agent** — Scrapes the top URL with BeautifulSoup
        3. **Writer Chain (LCEL)** — Drafts a structured report
        4. **Critic Chain (LCEL)** — Scores & reviews the report
        """
    )

    st.divider()
    st.subheader("Quick Topics")
    sample_topics = [
        "The impact of AI on the job market in 2026",
        "AI agents vs traditional RAG in production",
        "Latest trends in frontend web development 2026",
    ]
    for sample in sample_topics:
        if st.button(sample, use_container_width=True):
            st.session_state["topic_input"] = sample

# ====================================
# MAIN UI
# ====================================
st.title("🔬 Autonomous Multi-Agent Researcher")
st.write(
    "Enter any topic below. Four specialized agents/chains will search, scrape, "
    "write a structured report, and critique it automatically."
)

# Topic input
topic = st.text_input(
    "Research Topic",
    value=st.session_state.get("topic_input", ""),
    placeholder="e.g., The impact of AI on the job market in 2026",
)

run_btn = st.button("🚀 Start Research Pipeline", type="primary", use_container_width=False)

# ====================================
# RUN PIPELINE
# ====================================
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
        st.stop()

    state = {}

    with st.status("Running 4-step research pipeline...", expanded=True) as status:
        try:
            # Step 1: Search Agent
            st.write("🔎 **Step 1/4:** Search Agent is searching the web...")
            search_agent = build_search_agent()
            search_result = search_agent.invoke({
                "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
            })
            state["search_results"] = search_result["messages"][-1].content
            st.write("✅ Search completed.")

            # Step 2: Reader Agent
            st.write("📄 **Step 2/4:** Reader Agent is scraping the top resource...")
            reader_agent = build_reader_agent()
            reader_result = reader_agent.invoke({
                "messages": [(
                    "user",
                    f"Based on the following search results about '{topic}', "
                    f"pick the most relevant URL and scrape it for deeper content.\n\n"
                    f"Search Results:\n{state['search_results'][:800]}",
                )]
            })
            state["scraped_content"] = reader_result["messages"][-1].content
            st.write("✅ Scraping completed.")

            # Step 3: Writer Chain
            st.write("✍️ **Step 3/4:** Writer Chain is drafting the report...")
            research_combined = (
                f"SEARCH RESULTS:\n{state['search_results']}\n\n"
                f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
            )
            state["report"] = writer_chain.invoke({
                "topic": topic,
                "research": research_combined,
            })
            st.write("✅ Report drafted.")

            # Step 4: Critic Chain
            st.write("🧐 **Step 4/4:** Critic Chain is reviewing the report...")
            state["feedback"] = critic_chain.invoke({
                "report": state["report"]
            })
            st.write("✅ Review completed.")

            status.update(label="Research pipeline finished!", state="complete", expanded=False)

            # Save to session state so results persist on reruns/downloads
            st.session_state["last_state"] = state
            st.session_state["last_topic"] = topic

        except Exception as e:
            status.update(label="Pipeline failed", state="error", expanded=True)
            st.error(f"An error occurred: `{e}`")
            st.stop()

# ====================================
# DISPLAY RESULTS
# ====================================
if "last_state" in st.session_state:
    res = st.session_state["last_state"]
    saved_topic = st.session_state.get("last_topic", "research")

    st.divider()
    st.subheader(f"Results for: {saved_topic}")

    tab_report, tab_critic, tab_sources = st.tabs([
        "📑 Final Report",
        "🧐 Critic Feedback",
        "🔍 Raw Research & Scraped Content",
    ])

    with tab_report:
        st.markdown(res["report"])
        st.download_button(
            label="⬇️ Download Report (.md)",
            data=res["report"],
            file_name=f"{saved_topic.lower().replace(' ', '_')[:40]}_report.md",
            mime="text/markdown",
        )

    with tab_critic:
        st.info(res["feedback"])

    with tab_sources:
        with st.expander("Step 1: Search Results", expanded=True):
            st.markdown(res["search_results"])
        with st.expander("Step 2: Scraped Content", expanded=False):
            st.text(res["scraped_content"])