
import streamlit as st
import time
import threading

from pipeline import run_research_pipeline


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="ResearchX AI | Research Workspace",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #292052 0%, transparent 38%),
        radial-gradient(ellipse at 90% 10%, #172554 0%, transparent 35%),
        #080b16;
    color: #f8fafc;
}

/* Main content */
.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Hide default streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* Header */
.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 30px;
}

.brand-icon {
    background: linear-gradient(135deg, #8b5cf6, #4f46e5);
    padding: 12px 15px;
    border-radius: 14px;
    font-size: 25px;
    box-shadow: 0 0 25px #7c3aed55;
}

.brand-name {
    font-size: 25px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.brand-subtitle {
    color: #9299b0;
    font-size: 12px;
    letter-spacing: 2px;
}

/* Hero section */
.hero {
    position: relative;
    overflow: hidden;
    padding: 45px 40px;
    border-radius: 25px;
    background: linear-gradient(
        120deg,
        rgba(91, 33, 182, 0.35),
        rgba(30, 41, 99, 0.45)
    );
    border: 1px solid rgba(167, 139, 250, 0.25);
    margin-bottom: 30px;
}

.hero h1 {
    color: #ffffff;
    font-size: clamp(32px, 5vw, 48px);
    font-weight: 800;
    letter-spacing: -2px;
    margin-bottom: 12px;
}

.hero p {
    color: #c4b5fd;
    font-size: 16px;
    max-width: 650px;
}

.hero-tag {
    display: inline-block;
    color: #ddd6fe;
    background: #7c3aed33;
    border: 1px solid #a78bfa55;
    padding: 7px 13px;
    border-radius: 30px;
    font-size: 12px;
    margin-bottom: 18px;
}

/* Section heading */
.section-heading {
    font-size: 22px;
    color: #f8fafc;
    font-weight: 750;
    margin: 30px 0 15px 0;
}

/* Cards */
.glass-card {
    background: rgba(24, 29, 52, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 18px;
    padding: 22px;
    height: 100%;
}

.glass-card:hover {
    border-color: rgba(167, 139, 250, 0.5);
}

.step-number {
    color: #a78bfa;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.step-icon {
    font-size: 30px;
    margin: 12px 0;
}

.step-title {
    color: white;
    font-size: 17px;
    font-weight: 700;
}

.step-description {
    color: #9ca3af;
    font-size: 13px;
    margin-top: 8px;
    line-height: 1.5;
}

/* Input */
div[data-testid="stTextInput"] input {
    background: #151a2c;
    border: 1px solid #343b59;
    border-radius: 12px;
    color: white;
    padding: 14px;
}

div[data-testid="stTextInput"] input:focus {
    border-color: #8b5cf6;
    box-shadow: 0 0 0 1px #8b5cf6;
}

/* Buttons */
.stButton button {
    background: linear-gradient(100deg, #7c3aed, #4f46e5);
    border: none;
    border-radius: 12px;
    color: white;
    font-weight: 700;
    min-height: 45px;
    transition: 0.2s ease;
}

.stButton button:hover {
    background: linear-gradient(100deg, #8b5cf6, #6366f1);
    box-shadow: 0 0 20px #7c3aed55;
    color: white;
    border: none;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: rgba(24, 29, 52, 0.9);
    border: 1px solid #343b59;
    padding: 20px;
    border-radius: 16px;
}

div[data-testid="stMetricLabel"] {
    color: #a5b4fc;
}

div[data-testid="stMetricValue"] {
    color: white;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #151a2c;
    padding: 8px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    color: #a5b4fc;
    border-radius: 8px;
}

.stTabs [aria-selected="true"] {
    background: #49317e;
    color: white;
}

/* Output container */
.output-card {
    background: rgba(20, 25, 44, 0.9);
    border: 1px solid #343b59;
    border-radius: 16px;
    padding: 22px;
    margin-top: 12px;
}

/* Footer */
.footer {
    text-align: center;
    color: #737b94;
    font-size: 12px;
    padding: 25px 0 5px 0;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="brand">
    <div class="brand-icon">🔬</div>
    <div>
        <div class="brand-name">ResearchX AI</div>
        <div class="brand-subtitle">INTELLIGENT RESEARCH WORKSPACE</div>
    </div>
</div>

<div class="hero">
    <div class="hero-tag">✦ MULTI-AGENT RESEARCH SYSTEM</div>
    <h1>Turn Questions Into<br>Deep Research.</h1>
    <p>
        An intelligent research workspace powered by multiple AI agents.
        Discover information, analyse sources, generate reports
        and evaluate research — all in one place.
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# RESEARCH INPUT
# =====================================================

st.markdown(
    '<div class="section-heading">Start a new research project</div>',
    unsafe_allow_html=True
)

topic = st.text_input(
    "Research topic",
    placeholder="What would you like to research today?"
)

run_button = st.button(
    "✦  Generate Research Report",
    use_container_width=True
)


# =====================================================
# WORKFLOW OVERVIEW
# =====================================================

st.markdown(
    '<div class="section-heading">Your AI research team</div>',
    unsafe_allow_html=True
)

workflow = [
    (
        "01",
        "🔎",
        "Search Agent",
        "Finds recent information and discovers useful web resources."
    ),
    (
        "02",
        "📖",
        "Reader Agent",
        "Scrapes selected webpages and extracts deeper information."
    ),
    (
        "03",
        "✍️",
        "Writer Agent",
        "Transforms gathered research into a structured report."
    ),
    (
        "04",
        "🧠",
        "Critic Agent",
        "Reviews the report and provides constructive feedback."
    )
]

columns = st.columns(4)

for col, item in zip(columns, workflow):

    number, icon, title, description = item

    with col:
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="step-number">STEP {number}</div>
                <div class="step-icon">{icon}</div>
                <div class="step-title">{title}</div>
                <div class="step-description">{description}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =====================================================
# EXECUTION
# =====================================================

if run_button:

    if not topic.strip():

        st.warning("Please enter a research topic first.")

    else:

        st.markdown("---")

        st.markdown(
            '<div class="section-heading">Research execution</div>',
            unsafe_allow_html=True
        )

        result_holder = {}

        def execute_research():
            try:
                result_holder["result"] = run_research_pipeline(topic)
            except Exception as e:
                result_holder["error"] = str(e)

        worker = threading.Thread(
            target=execute_research,
            daemon=True
        )

        start_time = time.perf_counter()

        worker.start()

        status_box = st.empty()
        timer_box = st.empty()
        progress_bar = st.progress(0)

        status_box.info(
            "🔄 Research pipeline is running. Please wait..."
        )

        while worker.is_alive():

            elapsed = time.perf_counter() - start_time

            timer_box.metric(
                "⏱️ Total research time",
                f"{elapsed:.1f} sec"
            )

            time.sleep(0.5)

        worker.join()

        total_time = time.perf_counter() - start_time

        timer_box.metric(
            "⏱️ Total research time",
            f"{total_time:.2f} sec"
        )

        if "error" in result_holder:

            progress_bar.progress(0)
            status_box.error("Research execution failed.")
            st.exception(Exception(result_holder["error"]))

        else:

            result = result_holder["result"]

            progress_bar.progress(100)

            status_box.success(
                "✓ Research successfully completed!"
            )

            st.markdown("---")

            # SUMMARY
            st.markdown(
                '<div class="section-heading">Research overview</div>',
                unsafe_allow_html=True
            )

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Research status",
                "Completed",
                "Success"
            )

            c2.metric(
                "Total execution",
                f"{total_time:.2f}s"
            )

            c3.metric(
                "AI agents",
                "4",
                "Research team"
            )

            # RESULTS
            st.markdown(
                '<div class="section-heading">Research workspace</div>',
                unsafe_allow_html=True
            )

            tab1, tab2, tab3, tab4 = st.tabs([
                "📄  Final Report",
                "🔎  Search Results",
                "🌐  Scraped Content",
                "🧠  Critic Review"
            ])

            with tab1:

                st.markdown("### Your research report")

                st.markdown('<div class="output-card">', unsafe_allow_html=True)

                st.markdown(result["report"])

                st.markdown('</div>', unsafe_allow_html=True)

                st.download_button(
                    "⬇️ Download Report",
                    data=result["report"],
                    file_name="ResearchX_Report.md",
                    mime="text/markdown",
                    use_container_width=True
                )

            with tab2:

                st.markdown("### Information discovered")
                st.markdown('<div class="output-card">', unsafe_allow_html=True)
                st.write(result["search_results"])
                st.markdown('</div>', unsafe_allow_html=True)

            with tab3:

                st.markdown("### Extracted webpage content")
                st.markdown('<div class="output-card">', unsafe_allow_html=True)
                st.write(result["scraped_content"])
                st.markdown('</div>', unsafe_allow_html=True)

            with tab4:

                st.markdown("### Research evaluation")
                st.markdown('<div class="output-card">', unsafe_allow_html=True)
                st.write(result["feedback"])
                st.markdown('</div>', unsafe_allow_html=True)


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    <p>RESEARCHX AI © 2026</p>
    <p>Built with LangChain · Groq · Tavily · Streamlit</p>
</div>
""", unsafe_allow_html=True)
