
import streamlit as st
import time

from pipeline import run_research_pipeline


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="ResearchX AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #0B1020;
    color: #FFFFFF;
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1400px;
    padding-top: 2rem;
}

section[data-testid="stSidebar"] {
    background: #11182B;
    border-right: 1px solid #293650;
}

.hero {
    padding: 40px;
    border-radius: 20px;
    background: linear-gradient(120deg,#191D3C,#38265F,#171D38);
    border: 1px solid #59469A;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    color: white;
}

.hero p {
    color: #B7BBD2;
    font-size: 16px;
}

.agent-card {
    background: #151E32;
    border: 1px solid #303D5A;
    border-radius: 15px;
    padding: 20px;
    min-height: 145px;
}

.agent-card h3 {
    color: #B6A5FF;
    font-size: 17px;
}

.agent-card p {
    color: #A6B1C8;
    font-size: 13px;
}

.metric-card {
    background: #151E32;
    border: 1px solid #303D5A;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
}

.metric-card h2 {
    color: #B6A5FF;
    font-size: 28px;
}

.metric-card p {
    color: #A6B1C8;
}

.stButton > button {
    background: linear-gradient(90deg,#7357E8,#9A65EC);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 12px;
}

.stButton > button:hover {
    border: 1px solid #B6A5FF;
    color: white;
}

.stTextInput input {
    background: #151E32;
    color: white;
    border: 1px solid #394665;
}

.footer {
    text-align: center;
    color: #75819A;
    padding: 30px;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# SESSION STATE
# --------------------------------

if "research_data" not in st.session_state:
    st.session_state.research_data = None

if "topic" not in st.session_state:
    st.session_state.topic = ""


# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.markdown("""
    <h2 style="color:#B6A5FF;">🧠 ResearchX AI</h2>
    <p style="color:#8F9BB4;font-size:12px;">
    MULTI-AGENT RESEARCH SYSTEM
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### ⚡ Research Pipeline")

    st.markdown("""
    🔍 **01. Search Agent**

    Find reliable web sources.

    📖 **02. Reader Agent**

    Extract useful information.

    ✍️ **03. Writer Agent**

    Generate research reports.

    🛡️ **04. Critic Agent**

    Evaluate report quality.
    """)

    st.divider()

    st.markdown("### ⚙️ Technologies")

    st.caption("LangChain")
    st.caption("Groq LLM")
    st.caption("Tavily Search")
    st.caption("Streamlit")


# --------------------------------
# HERO SECTION
# --------------------------------

st.markdown("""
<div class="hero">
    <h1>Research Smarter. Discover Deeper. ✨</h1>
    <p>
    Your intelligent AI research team.
    Search, read, write and evaluate information
    automatically using multiple AI agents.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------
# RESEARCH INPUT
# --------------------------------

st.markdown("## 🔎 Start Your Research")

with st.form("research_form"):

    topic = st.text_input(
        "Enter your research topic",
        placeholder="e.g. Impact of AI on Healthcare..."
    )

    submitted = st.form_submit_button(
        "🚀 Start AI Research",
        use_container_width=True
    )


# --------------------------------
# RUN EXISTING PIPELINE
# --------------------------------

if submitted:

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        st.session_state.research_data = None
        st.session_state.topic = topic.strip()

        st.markdown("## ⚡ Research in Progress")

        progress = st.progress(0)

        status = st.empty()

        agent_area = st.empty()

        agents = [
            ("🔍", "Search Agent"),
            ("📖", "Reader Agent"),
            ("✍️", "Writer Agent"),
            ("🛡️", "Critic Agent")
        ]

        try:

            with st.spinner("Your AI research team is working..."):

                # Show initial agent status
                for i, (emoji, name) in enumerate(agents):

                    status.info(
                        f"{emoji} {name} is being initialized..."
                    )

                    agent_area.markdown(
                        f"**Research Pipeline: Step {i+1}/4**"
                    )

                    progress.progress((i + 1) / 4)

                # CALL YOUR ORIGINAL PIPELINE
                result = run_research_pipeline(
                    topic.strip()
                )

            st.session_state.research_data = result

            progress.progress(1.0)

            status.success(
                "🎉 All four agents completed successfully!"
            )

            st.balloons()

        except Exception as e:

            status.error("Research pipeline failed.")

            st.exception(e)


# --------------------------------
# DISPLAY RESULTS
# --------------------------------

if st.session_state.research_data:

    data = st.session_state.research_data

    st.divider()

    st.markdown("## 📊 Research Dashboard")

    st.markdown(
        f"**Research Topic:** {st.session_state.topic}"
    )

    # METRICS

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        (c1, "04", "AI Agents"),
        (c2, "01", "Research Report"),
        (c3, "01", "Critic Review"),
        (c4, "100%", "Completed")
    ]

    for col, value, label in metrics:

        with col:

            st.markdown(f"""
            <div class="metric-card">
                <h2>{value}</h2>
                <p>{label}</p>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    # RESULT TABS

    tab1, tab2, tab3, tab4 = st.tabs([
        "📄 Final Report",
        "🔍 Search Results",
        "📚 Scraped Content",
        "🛡️ Critic Review"
    ])

    with tab1:

        st.markdown("### 📄 Your Research Report")

        st.markdown(data["report"])

        st.download_button(
            "⬇️ Download Research Report",
            data=data["report"],
            file_name="research_report.md",
            mime="text/markdown",
            use_container_width=True
        )

    with tab2:

        st.markdown("### 🔍 Search Agent Results")

        st.text_area(
            "Search Results",
            data["search_results"],
            height=400
        )

    with tab3:

        st.markdown("### 📚 Reader Agent Results")

        st.text_area(
            "Scraped Content",
            data["scraped_content"],
            height=400
        )

    with tab4:

        st.markdown("### 🛡️ Critic Evaluation")

        st.markdown(data["feedback"])


# --------------------------------
# FOOTER
# --------------------------------

st.markdown("""
<div class="footer">
    BUILT WITH ❤️ USING LANGCHAIN · GROQ · TAVILY · STREAMLIT
    <br><br>
    RESEARCHX AI © 2026
</div>
""", unsafe_allow_html=True)
