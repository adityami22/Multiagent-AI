import time

import streamlit as st

from agents import build_reader_agent, build_search_agent, writter_chain, critic_chain

st.set_page_config(
    page_title="Deep Research Desk",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =====================================================================
# Styling
# =====================================================================
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');

:root {
  --bg: #0a0e1a;
  --surface: rgba(255,255,255,0.045);
  --surface-2: rgba(255,255,255,0.075);
  --line: rgba(255,255,255,0.10);
  --text: #e8ebf5;
  --muted: #8d95ad;
  --violet: #8b7bff;
  --cyan: #3dd9f5;
  --green: #4ade9a;
  --amber: #ffc857;
  --red: #ff6b7a;
}

html, body, [class*="css"], .stApp { font-family: 'Inter', sans-serif; color: var(--text); }
.stApp {
  background:
    radial-gradient(900px 500px at 12% -8%, rgba(139,123,255,0.22), transparent 60%),
    radial-gradient(800px 480px at 95% 0%, rgba(61,217,245,0.14), transparent 55%),
    var(--bg);
}
[data-testid="stHeader"], footer, #MainMenu { display: none !important; }
.block-container { max-width: 1120px; padding-top: 2.2rem; padding-bottom: 4rem; }

h1, h2, h3, h4 { font-family: 'Space Grotesk', sans-serif; letter-spacing: -0.01em; color: var(--text); }

/* ---------- Hero ---------- */
.hero { margin-bottom: 1.6rem; }
.badge {
  display: inline-block; padding: 4px 12px; border-radius: 999px;
  background: rgba(139,123,255,0.14); border: 1px solid rgba(139,123,255,0.35);
  color: #c4bbff; font-size: 0.78rem; font-weight: 500; margin-bottom: 14px;
}
.hero h1 { font-size: 3rem; line-height: 1.05; margin: 0 0 10px 0; font-weight: 700; }
.hero p { color: var(--muted); font-size: 1.08rem; max-width: 640px; margin: 0; }

/* ---------- Input ---------- */
.stTextInput label { display: none; }
.stTextInput input {
  background: var(--surface) !important; border: 1px solid var(--line) !important;
  border-radius: 14px !important; color: var(--text) !important;
  padding: 16px 18px !important; font-size: 1.05rem !important;
}
.stTextInput input:focus {
  border-color: var(--violet) !important; box-shadow: 0 0 0 3px rgba(139,123,255,0.25) !important;
}
.stTextInput input::placeholder { color: #667090 !important; }

/* ---------- Buttons ---------- */
.stButton > button, [data-testid="stDownloadButton"] > button {
  border-radius: 12px; border: 1px solid var(--line); background: var(--surface);
  color: var(--text); font-weight: 500; padding: 0.55rem 1rem; transition: all .15s ease;
}
.stButton > button:hover, [data-testid="stDownloadButton"] > button:hover {
  border-color: var(--violet); background: var(--surface-2); color: #fff;
}
.stButton > button[kind="primary"] {
  background: linear-gradient(135deg, #7b6bff 0%, #3dd9f5 140%);
  border: none; color: #08101f; font-weight: 600; padding: 0.85rem 1.2rem; font-size: 1.02rem;
}
.stButton > button[kind="primary"]:hover { filter: brightness(1.1); color: #08101f; }

/* ---------- Pipeline tracker ---------- */
.tracker { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin: 1.4rem 0 0.6rem; }
.agent {
  position: relative; padding: 18px 16px; border-radius: 16px;
  background: var(--surface); border: 1px solid var(--line);
  transition: border-color .25s ease, background .25s ease;
}
.agent:not(:last-child)::after {
  content: ""; position: absolute; top: 50%; right: -15px; width: 16px; height: 2px;
  background: var(--line);
}
.agent .icon {
  width: 42px; height: 42px; border-radius: 12px; display: flex; align-items: center;
  justify-content: center; font-size: 1.3rem; background: var(--surface-2); margin-bottom: 12px;
}
.agent .name { font-family: 'Space Grotesk', sans-serif; font-weight: 600; font-size: 1.02rem; }
.agent .role { color: var(--muted); font-size: 0.84rem; margin: 2px 0 12px; }
.agent .status { font-size: 0.82rem; font-weight: 500; display: flex; align-items: center; gap: 8px; color: var(--muted); }
.dot { width: 9px; height: 9px; border-radius: 50%; background: #4a5270; display: inline-block; }

.agent.running { border-color: var(--violet); background: rgba(139,123,255,0.10); }
.agent.running .status { color: #c4bbff; }
.agent.running .dot { background: var(--violet); animation: pulse 1.1s ease-out infinite; }
.agent.done { border-color: rgba(74,222,154,0.45); }
.agent.done .status { color: var(--green); }
.agent.done .dot { background: var(--green); }
.agent.error { border-color: var(--red); }
.agent.error .status { color: var(--red); }
.agent.error .dot { background: var(--red); }

@keyframes pulse {
  0%   { box-shadow: 0 0 0 0 rgba(139,123,255,0.7); }
  100% { box-shadow: 0 0 0 10px rgba(139,123,255,0); }
}
@media (prefers-reduced-motion: reduce) { .agent.running .dot { animation: none; } }

/* ---------- Stats ---------- */
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin: 1.4rem 0 1rem; }
.stat { padding: 16px 18px; border-radius: 16px; background: var(--surface); border: 1px solid var(--line); }
.stat .label { color: var(--muted); font-size: 0.82rem; }
.stat .value { font-family: 'Space Grotesk', sans-serif; font-size: 1.9rem; font-weight: 700; margin-top: 2px; }

.timebar { display: flex; height: 12px; border-radius: 999px; overflow: hidden; background: var(--surface); border: 1px solid var(--line); }
.timebar span { display: block; height: 100%; }
.timelegend { display: flex; flex-wrap: wrap; gap: 18px; margin: 10px 0 1.6rem; font-size: 0.84rem; color: var(--muted); }
.timelegend i { display: inline-block; width: 10px; height: 10px; border-radius: 3px; margin-right: 7px; }

/* ---------- Tabs ---------- */
.stTabs [data-baseweb="tab-list"] { gap: 6px; border-bottom: 1px solid var(--line); }
.stTabs [data-baseweb="tab"] {
  height: 46px; padding: 0 16px; border-radius: 10px 10px 0 0; color: var(--muted);
  background: transparent; font-weight: 500;
}
.stTabs [aria-selected="true"] { color: #fff !important; }
.stTabs [data-baseweb="tab-highlight"] { background: var(--violet) !important; height: 3px; }
.stTabs [data-baseweb="tab-border"] { display: none; }

/* ---------- Report / content ---------- */
[data-testid="stVerticalBlockBorderWrapper"] {
  background: var(--surface); border: 1px solid var(--line) !important; border-radius: 18px;
}
[data-testid="stVerticalBlockBorderWrapper"] p, [data-testid="stVerticalBlockBorderWrapper"] li {
  line-height: 1.75; font-size: 1.02rem; color: #d7dbea;
}
[data-testid="stVerticalBlockBorderWrapper"] h1,
[data-testid="stVerticalBlockBorderWrapper"] h2,
[data-testid="stVerticalBlockBorderWrapper"] h3 { margin-top: 1.4rem; }
[data-testid="stVerticalBlockBorderWrapper"] a { color: var(--cyan); }

.critic-note {
  border-left: 3px solid var(--amber); background: rgba(255,200,87,0.07);
  padding: 14px 18px; border-radius: 0 12px 12px 0; color: #f2e3bd; margin-bottom: 12px; font-size: 0.95rem;
}

/* ---------- Empty state ---------- */
.empty {
  margin-top: 1.6rem; padding: 28px; border-radius: 18px; border: 1px dashed var(--line);
  color: var(--muted); text-align: center;
}
.empty b { color: var(--text); }

.chips-label { color: var(--muted); font-size: 0.86rem; margin: 14px 0 6px; }

@media (max-width: 820px) {
  .tracker { grid-template-columns: repeat(2, 1fr); }
  .agent:not(:last-child)::after { display: none; }
  .stats { grid-template-columns: 1fr; }
  .hero h1 { font-size: 2.2rem; }
}
"""
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

# =====================================================================
# Helpers
# =====================================================================
AGENTS = [
    ("🔎", "Search agent", "Finds recent, reliable sources", "#8b7bff"),
    ("📖", "Reader agent", "Scrapes the best page in depth", "#3dd9f5"),
    ("✍️", "Writer", "Drafts the full report", "#4ade9a"),
    ("🧐", "Critic", "Reviews and scores the draft", "#ffc857"),
]

EXAMPLES = [
    "Solid-state batteries in 2026",
    "How do AI agents use tools?",
    "State of quantum computing",
    "Future of renewable energy in India",
]


def tracker_html(states, times):
    labels = {"idle": "Waiting", "running": "Working...", "error": "Failed"}
    cards = []
    for i, (icon, name, role, _) in enumerate(AGENTS):
        s = states[i]
        status = f"Done in {times[i]}s" if s == "done" else labels[s]
        cards.append(
            f'<div class="agent {s}"><div class="icon">{icon}</div>'
            f'<div class="name">{name}</div><div class="role">{role}</div>'
            f'<div class="status"><span class="dot"></span>{status}</div></div>'
        )
    return f'<div class="tracker">{"".join(cards)}</div>'


def timebar_html(times):
    total = sum(times) or 1
    segs, legend = [], []
    for (_, name, _, color), t in zip(AGENTS, times):
        pct = round(t / total * 100, 1)
        segs.append(f'<span style="width:{pct}%;background:{color}"></span>')
        legend.append(f'<span><i style="background:{color}"></i>{name} {t}s</span>')
    return (
        f'<div class="timebar">{"".join(segs)}</div>'
        f'<div class="timelegend">{"".join(legend)}</div>'
    )


def as_text(value) -> str:
    return value if isinstance(value, str) else getattr(value, "content", str(value))


def set_topic(t):
    st.session_state.topic_input = t


# =====================================================================
# Session state
# =====================================================================
st.session_state.setdefault("result", None)
st.session_state.setdefault("times", [None] * 4)
st.session_state.setdefault("topic_input", "")
st.session_state.setdefault("last_topic", "")


# =====================================================================
# Pipeline (same logic as pipeline.py, with live tracker updates)
# =====================================================================
def run_pipeline(topic, tracker):
    states = ["idle"] * 4
    times = [0.0] * 4
    state = {}

    def paint():
        tracker.markdown(tracker_html(states, times), unsafe_allow_html=True)

    def step(i, fn):
        states[i] = "running"
        paint()
        t0 = time.time()
        try:
            out = fn()
        except Exception:
            states[i] = "error"
            paint()
            raise
        times[i] = round(time.time() - t0, 2)
        states[i] = "done"
        paint()
        return out

    def do_search():
        agent = build_search_agent()
        r = agent.invoke({"messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]})
        return r["messages"][-1].content

    def do_read():
        agent = build_reader_agent()
        r = agent.invoke({"messages": [
            ("user",
             f"Based on the following search results about '{topic}', "
             f"pick the most relevant URL and scrape it for deeper content.\n\n"
             f"Search Results:\n{state['search_results'][:800]}")
        ]})
        return r["messages"][-1].content

    def do_write():
        research = (
            f"SEARCH RESULTS : \n {state['search_results']} \n\n"
            f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
        )
        return writter_chain.invoke({"topic": topic, "research": research})

    def do_critic():
        return critic_chain.invoke({"report": state["report"]})

    state["search_results"] = step(0, do_search)
    state["scraped_content"] = step(1, do_read)
    state["report"] = step(2, do_write)
    state["feedback"] = step(3, do_critic)
    return state, times


# =====================================================================
# Layout
# =====================================================================
st.markdown(
    """
    <div class="hero">
      <span class="badge">Multi-agent research</span>
      <h1>Ask once. Four agents do the research.</h1>
      <p>A search agent, a reader, a writer and a critic work in sequence and hand you a reviewed report.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col_in, col_btn = st.columns([5, 1.2], vertical_alignment="center")
with col_in:
    st.text_input(
        "Research topic",
        key="topic_input",
        placeholder="What do you want researched? e.g. Impact of AI on healthcare",
    )
with col_btn:
    run_clicked = st.button("Start research", type="primary", use_container_width=True)

st.markdown('<div class="chips-label">Try an example</div>', unsafe_allow_html=True)
chip_cols = st.columns(len(EXAMPLES))
for c, ex in zip(chip_cols, EXAMPLES):
    c.button(ex, key=f"ex_{ex}", on_click=set_topic, args=(ex,), use_container_width=True)

tracker = st.empty()
has_result = st.session_state.result is not None
if has_result:
    tracker.markdown(tracker_html(["done"] * 4, st.session_state.times), unsafe_allow_html=True)
else:
    tracker.markdown(tracker_html(["idle"] * 4, [0] * 4), unsafe_allow_html=True)

# ---------- Run ----------
if run_clicked:
    topic = st.session_state.topic_input.strip()
    if not topic:
        st.warning("Enter a topic first, or pick one of the examples above.")
    else:
        try:
            result, times = run_pipeline(topic, tracker)
            st.session_state.result = result
            st.session_state.times = times
            st.session_state.last_topic = topic
            has_result = True
        except Exception as e:
            st.error(f"The pipeline stopped with an error: {e}")

# ---------- Results ----------
if has_result:
    result = st.session_state.result
    times = st.session_state.times
    report = as_text(result["report"])
    feedback = as_text(result["feedback"])

    words = len(report.split())
    total = round(sum(times), 1)

    st.markdown(
        f"""
        <div class="stats">
          <div class="stat"><div class="label">Topic</div>
            <div class="value" style="font-size:1.15rem;line-height:1.4">{st.session_state.last_topic}</div></div>
          <div class="stat"><div class="label">Total time</div><div class="value">{total}s</div></div>
          <div class="stat"><div class="label">Report length</div><div class="value">{words:,} words</div></div>
        </div>
        {timebar_html(times)}
        """,
        unsafe_allow_html=True,
    )

    t_report, t_critic, t_search, t_scrape = st.tabs(
        ["Report", "Critic review", "Search results", "Scraped page"]
    )

    with t_report:
        with st.container(border=True):
            st.markdown(report)
        d1, d2, _ = st.columns([1.2, 1.2, 4])
        d1.download_button(
            "Download .md", report, file_name="research_report.md", mime="text/markdown",
            use_container_width=True,
        )
        d2.download_button(
            "Download .txt", report, file_name="research_report.txt", mime="text/plain",
            use_container_width=True,
        )

    with t_critic:
        st.markdown(
            '<div class="critic-note">This is the critic agent\'s review of the draft above.</div>',
            unsafe_allow_html=True,
        )
        with st.container(border=True):
            st.markdown(feedback)

    with t_search:
        with st.container(border=True):
            st.markdown(as_text(result["search_results"]))

    with t_scrape:
        with st.container(border=True):
            st.markdown(as_text(result["scraped_content"]))

    if st.button("Clear results"):
        st.session_state.result = None
        st.session_state.times = [None] * 4
        st.session_state.last_topic = ""
        st.rerun()
else:
    st.markdown(
        '<div class="empty"><b>No research yet.</b><br>'
        "Enter a topic and press <b>Start research</b>. Each agent lights up as it works.</div>",
        unsafe_allow_html=True,
    )