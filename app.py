import streamlit as st
import time

st.set_page_config(layout="wide")
st.title('Eric Zhang')

# ---------------------------------------------------------
# Global CSS (applies to all slides)
# ---------------------------------------------------------
st.markdown("""
<style>
.block-container {
    padding-top: 3rem !important;   /* reduce this number to tighten further */
}

.slide-box {
    border: 2px solid black;
    padding: 40px;
    width: 70%;
    min-height: 350px;
    margin-left: auto;
    margin-right: auto;
    text-align: justify;
}

.slide-title {
    font-weight: bold;
    font-size: 48px;
    text-align: center;
    margin-bottom: 20px;
}

.slide-text {
    font-size: 26px;
    line-height: 1.5;
}
            
.slide-number {
    text-align: center;
    font-size: 18px;
    color: gray;
    margin-top: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Slide content (clean + minimal)
# ---------------------------------------------------------
slides = [
    {
        "slide_no": 1,
        "title": "Introduction",
        "text": "I’m a quantitative developer building high‑performance data and modelling systems for financial markets."
    },
    {
        "slide_no": 2,
        "title": "Technical Foundation",
        "text": "My toolkit spans Python, C/C++, Spark, Go, SQL, and distributed compute — with a focus on cloud performance and scalability."
    },
    {
        "slide_no": 3,
        "title": "Cloud & Data Engineering",
        "text": "I design and build ETL pipelines across AWS and Azure, integrating on‑prem and cloud environments for large‑scale investment data workloads."
    },
    {
        "slide_no": 4,
        "title": "Investment Data Expertise",
        "text": "I work extensively with equities and futures tick data, vendor feeds like Bloomberg and Refinitiv, and index data such as MSCI."
    },
    {
        "slide_no": 5,
        "title": "Research‑to‑Production",
        "text": "I operationalise research models: optimising code, packaging components, and deploying them into automated, scalable pipelines."
    },
    {
        "slide_no": 6,
        "title": "Collaboration",
        "text": "I work closely with researchers, traders, and portfolio managers to align data, modelling assumptions, and system design."
    },
    {
        "slide_no": 7,
        "title": "Why This Matters",
        "text": "My focus is building systems that reduce latency, increase reliability, and give decision‑makers clearer, faster insight."
    },
    {
        "slide_no": 8,
        "title": "Highlighted Projects",
        "text": "Here are four examples that show the range of problems I solve — from liquidity and volatility to portfolio optimisation and NLP."
    },
    {
        "slide_no": 9,
        "title": "Liquidity Projection Dashboard",
        "text": "Built with a quant researcher: Tick data ETL pipeline + distributed compute backtesting engine + live web visualisation. As far as I know, the only bespoke liquidity tool of its kind in the Australian superannuation industry."
    },
    {
        "slide_no": 10,
        "title": "Volatility Forecasting Web App",
        "text": "Integrated an R‑based volatility model with a Python pipeline using Dockerised Azure ML components. Successfully forecasted volatility swings during the April 2025 Liberation Day tariffs event."
    },
    {
        "slide_no": 11,
        "title": "Stock Portfolio Optimiser",
        "text": "Built a Monte Carlo simulation app that maximized Sharpe ratio and plotted efficient frontiers. Finalist in the NAB–AWS Open Finance Challenge; earmarked as a potential customer‑facing feature."
    },
    {
        "slide_no": 12,
        "title": "NLP Legislative Summarisation",
        "text": "Partnered with legal researchers to build an NLP app that summarised offences and penalties from legislation — a key step in digitising Victoria’s court system."
    },
    {
        "slide_no": 13,
        "title": "Recent Career Highlights AustralianSuper",
        "text": "Quantitative developer building pipelines, optimising models, and delivering real‑time tools for investment professionals and researchers."
    },
    {
        "slide_no": 14,
        "title": "NAB",
        "text": "Developed quantitative models, improved legacy systems, and built tools to streamline data workflows. Also created the Monte Carlo optimiser."
    },
    {
        "slide_no": 15,
        "title": "Court Services Victoria",
        "text": "Worked on Azure cloud architecture for the Case Management System and built the NLP legislation summarisation tool."
    },
    {
        "slide_no": 16,
        "title": "What I Bring",
        "text": "Engineering depth, quantitative understanding, and the ability to turn research into scalable, production‑ready systems."
    },
    {
        "slide_no": 17,
        "title": "How I Work",
        "text": "I focus on clarity, performance, and collaboration — building tools that make investment process more effective."
    },
    {
        "slide_no": 18,
        "title": "Impact",
        "text": "My work accelerates research cycles, improves model reliability, and gives investment teams real‑time insight into markets."
    },
    {
        "slide_no": 19,
        "title": "Looking Ahead",
        "text": "I’m excited about roles where markets, data, and engineering intersect — and where I can keep building high‑impact systems."
    },
    {
        "slide_no": 20,
        "title": "Closing",
        "text": "A career shaped by building tools that matter — and always pushing a better solution."
    }

]

# ---------------------------------------------------------
# Session state
# ---------------------------------------------------------
if "index" not in st.session_state:
    st.session_state.index = 0

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

# ---------------------------------------------------------
# Navigation buttons
# ---------------------------------------------------------
col1, col2, col3 = st.columns([1, 1, 10])

with col1:
    if st.button("Previous"):
        st.session_state.index = (st.session_state.index - 1) % len(slides)
        st.session_state.start_time = time.time()

with col2:
    if st.button("Next"):
        st.session_state.index = (st.session_state.index + 1) % len(slides)
        st.session_state.start_time = time.time()

# ---------------------------------------------------------
# Timer + progress bar
# ---------------------------------------------------------
elapsed = time.time() - st.session_state.start_time
duration = 20
progress = min(elapsed / duration, 1.0)
remaining = max(duration - int(elapsed), 0)

st.progress(progress)
st.markdown(
    f"<h3 style='text-align:center; color:gray;'>Time left: {remaining}s</h3>",
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# Render slide
# ---------------------------------------------------------
slide = slides[st.session_state.index]

html = f"""
<div class="slide-box">
    <div class="slide-title">{slide['title']}</div>
    <div class="slide-text">{slide['text']}</div>
    <div class="slide-number">Slide {slide['slide_no']} of {len(slides)}</div>
</div>
"""

st.markdown(html, unsafe_allow_html=True)

if progress < 1.0: 
    time.sleep(0.1) 
    st.rerun()


