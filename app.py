import os
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="BioAI Research Lab",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Curated learning content
# -----------------------------
PAPERS = [
    {
        "year": 2024,
        "title": "Machine learning to predict antimicrobial resistance: future applications in clinical practice?",
        "authors": "Kherabi Y. et al.",
        "journal": "Infectious Diseases Now",
        "kind": "Review",
        "topic": "Resistance prediction",
        "summary": "A review of 36 studies examining machine-learning approaches to predict antimicrobial resistance. The authors describe potential clinical value while emphasizing the need for implementation studies and evaluation in real care settings.",
        "doi": "10.1016/j.idnow.2024.104864",
        "url": "https://doi.org/10.1016/j.idnow.2024.104864",
        "takeaway": "Machine learning may support resistance prediction, but usefulness depends on external validation, local data and careful clinical evaluation.",
    },
    {
        "year": 2024,
        "title": "Artificial intelligence tools for the identification of antibiotic resistance genes",
        "authors": "Olatunji I. et al.",
        "journal": "Frontiers in Microbiology",
        "kind": "Review",
        "topic": "Resistance genes",
        "summary": "Reviews AI approaches for identifying and classifying antimicrobial-resistance genes in genomic and plasmid sequences, alongside potential applications and limitations.",
        "doi": "10.3389/fmicb.2024.1437602",
        "url": "https://doi.org/10.3389/fmicb.2024.1437602",
        "takeaway": "AI can help researchers screen genomic data for resistance-associated genes, but predictions still require biological interpretation and validation.",
    },
    {
        "year": 2024,
        "title": "Machine learning-based antibiotic resistance prediction models: An updated systematic review and meta-analysis",
        "authors": "Lv G. and Wang Y.",
        "journal": "Technology and Health Care",
        "kind": "Systematic review and meta-analysis",
        "topic": "Resistance prediction",
        "summary": "Synthesizes 22 studies of machine-learning models for antibiotic-resistance prediction. It reports promising discrimination overall, while noting substantial heterogeneity and risk-of-bias concerns.",
        "doi": "10.3233/THC-240119",
        "url": "https://doi.org/10.3233/THC-240119",
        "takeaway": "Good-looking model metrics do not automatically mean a model is reliable in a different hospital or population.",
    },
    {
        "year": 2024,
        "title": "From Data to Decisions: Leveraging Artificial Intelligence and Machine Learning in Combating Antimicrobial Resistance",
        "authors": "Pérez de la Lastra J. M. et al.",
        "journal": "Journal of Medical Systems",
        "kind": "Review",
        "topic": "Drug discovery and surveillance",
        "summary": "Discusses AI and machine learning applications across pathogen identification, resistance-pattern analysis, treatment-outcome prediction and discovery of new antimicrobial agents.",
        "doi": "10.1007/s10916-024-02089-5",
        "url": "https://doi.org/10.1007/s10916-024-02089-5",
        "takeaway": "AMR research is a connected problem spanning laboratory data, clinical information, surveillance and antimicrobial discovery.",
    },
    {
        "year": 2024,
        "title": "Assessing computational predictions of antimicrobial resistance phenotypes from microbial genomes",
        "authors": "Research article (2024)",
        "journal": "Genome Medicine / open-access article",
        "kind": "Benchmarking study",
        "topic": "Genomics",
        "summary": "Benchmarks computational approaches for predicting resistance phenotypes from microbial genomes across multiple species–antibiotic datasets, showing that performance varies across datasets and methods.",
        "doi": "PMC11070729",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11070729/",
        "takeaway": "Model performance is context-dependent; benchmarking across species, antibiotics and data splits matters.",
    },
]

# Explicitly illustrative data for exploring chart interactions. Not surveillance data.
DEMO_DATA = pd.DataFrame(
    [
        ["E. coli", "Example antibiotic A", 18],
        ["E. coli", "Example antibiotic B", 31],
        ["K. pneumoniae", "Example antibiotic A", 27],
        ["K. pneumoniae", "Example antibiotic B", 44],
        ["P. aeruginosa", "Example antibiotic A", 22],
        ["P. aeruginosa", "Example antibiotic B", 36],
        ["S. aureus", "Example antibiotic A", 14],
        ["S. aureus", "Example antibiotic B", 25],
    ],
    columns=["Organism", "Illustrative category", "Illustrative percentage"],
)

TOPIC_GUIDES = {
    "Resistance prediction": "Machine-learning models can combine clinical history, laboratory susceptibility results and other relevant features to estimate the likelihood of resistance. Researchers must test these models on independent data and assess whether they work across hospitals and populations.",
    "Resistance genes": "AI methods can help identify patterns in bacterial DNA and plasmid sequences that are associated with antimicrobial-resistance genes. A sequence-based prediction is not the same as a confirmed laboratory susceptibility result.",
    "Genomics": "Whole-genome sequencing provides large amounts of microbial genetic information. Computational models can learn associations between genomic features and observed resistance phenotypes, but data quality and species-specific differences matter.",
    "Drug discovery and surveillance": "AI can help screen candidate molecules, organize surveillance information and detect patterns across large datasets. Computational predictions are starting points for laboratory experiments, not proof that a compound is safe or effective.",
}


def get_secret(name: str):
    try:
        return st.secrets.get(name)
    except Exception:
        return os.getenv(name)


def local_research_answer(question: str) -> str:
    q = question.lower()
    matched = []
    for paper in PAPERS:
        if any(term in q for term in ["gene", "genom", "dna", "plasmid"]) and paper["topic"] == "Resistance genes":
            matched.append(paper)
        elif any(term in q for term in ["drug", "discover", "molecule", "surveillance"]) and paper["topic"] == "Drug discovery and surveillance":
            matched.append(paper)
        elif any(term in q for term in ["predict", "model", "machine learning", "resistance"]) and paper["topic"] == "Resistance prediction":
            matched.append(paper)
    if not matched:
        matched = PAPERS[:3]
    lines = [
        "### Research assistant (offline reference mode)",
        "Here is a starting point based on the curated references in this demo:",
    ]
    for p in matched[:3]:
        lines.append(f"- **{p['title']}** ({p['year']}). {p['takeaway']} [Source]({p['url']})")
    lines.append("\n**Critical check:** Treat this as a literature-navigation aid. Read the original papers, verify every claim and do not use this demo to make patient-care or antibiotic-selection decisions.")
    return "\n".join(lines)


def ai_answer(question: str) -> str:
    api_key = get_secret("OPENAI_API_KEY")
    model = get_secret("OPENAI_MODEL") or "gpt-4o-mini"
    if not api_key:
        return local_research_answer(question)
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        context = "\n".join(
            f"- {p['title']} ({p['year']}): {p['summary']} Source: {p['url']}"
            for p in PAPERS
        )
        response = client.chat.completions.create(
            model=model,
            temperature=0.2,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an educational biomedical research assistant. Answer only at a general research-literacy level. "
                        "Use the supplied reference summaries as context, distinguish established findings from hypotheses, and say when evidence is insufficient. "
                        "Do not provide patient-specific advice, diagnoses, or antibiotic treatment recommendations. "
                        "Do not invent citations. Keep the answer concise and remind the user to check original papers.\n\n"
                        + context
                    ),
                },
                {"role": "user", "content": question},
            ],
        )
        return response.choices[0].message.content or "I couldn't generate an answer. Please try again."
    except Exception as exc:
        return f"The optional AI service could not be reached ({type(exc).__name__}). You can still use the offline reference mode below.\n\n{local_research_answer(question)}"


# -----------------------------
# Sidebar navigation
# -----------------------------
st.sidebar.markdown("# 🧬 BioAI Research Lab")
st.sidebar.caption("An educational explorer of AI and antimicrobial-resistance research")
page = st.sidebar.radio(
    "Navigate",
    ["Overview", "Research library", "Data lab", "AI research assistant", "Workflow & methodology"],
)
st.sidebar.divider()
st.sidebar.caption("Student research prototype • Python backend")

# -----------------------------
# Header
# -----------------------------
st.markdown(
    "<div class='hero'><div class='eyebrow'>BIOMEDICAL RESEARCH • ARTIFICIAL INTELLIGENCE</div>"
    "<h1>BioAI Research Lab</h1><p>Explore how AI helps researchers understand antimicrobial resistance — from genomic patterns to resistance prediction and discovery.</p></div>",
    unsafe_allow_html=True,
)

if page == "Overview":
    st.subheader("Why this research matters")
    st.write(
        "Antimicrobial resistance (AMR) occurs when microorganisms no longer respond to antimicrobial medicines. "
        "AI and machine learning may help researchers find patterns in genomic, laboratory and clinical datasets, "
        "but predictions need careful validation before they can support real-world decisions."
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Research focus", "AMR")
    c2.metric("Curated references", str(len(PAPERS)))
    c3.metric("Core methods", "ML • Genomics • NLP")
    st.info("WHO's 2025 global surveillance report analysed more than 23 million bacteriologically confirmed cases, with data reported by 104 countries for 2023. See the source in the reading list below.")
    st.subheader("Where AI can contribute")
    cards = st.columns(2)
    items = [
        ("🧬 Genomic analysis", "Screen DNA and plasmid sequence data for patterns associated with resistance genes."),
        ("📈 Resistance prediction", "Study relationships between laboratory results, patient-level features and resistance outcomes."),
        ("🔎 Drug discovery", "Prioritize candidate molecules for further laboratory investigation."),
        ("🌍 Surveillance", "Help organize large datasets and identify patterns that may deserve further investigation."),
    ]
    for col, (title, body) in zip(cards * 2, items):
        with col:
            st.markdown(f"<div class='feature'><h3>{title}</h3><p>{body}</p></div>", unsafe_allow_html=True)
    st.subheader("Start exploring")
    st.write("Use the Research library to browse published literature, the Data lab to explore a clearly labelled demonstration dataset, or the AI research assistant to develop a research question.")
    st.markdown("**Important:** This is an educational research prototype. It is not a diagnostic system and must not be used to choose antibiotics or guide patient treatment.")

elif page == "Research library":
    st.subheader("Curated research library")
    st.write("Search and filter selected papers and reviews about AI, machine learning and antimicrobial resistance.")
    left, right = st.columns([2, 1])
    with left:
        search = st.text_input("Search title, topic or summary", placeholder="e.g. genomic prediction")
    with right:
        topic_filter = st.selectbox("Research area", ["All"] + sorted({p["topic"] for p in PAPERS}))
    filtered = PAPERS
    if topic_filter != "All":
        filtered = [p for p in filtered if p["topic"] == topic_filter]
    if search:
        term = search.lower()
        filtered = [p for p in filtered if term in (p["title"] + p["summary"] + p["topic"] + p["authors"]).lower()]
    st.caption(f"Showing {len(filtered)} of {len(PAPERS)} references")
    for p in filtered:
        with st.expander(f"{p['year']} · {p['title']}"):
            st.caption(f"{p['authors']} · {p['journal']} · {p['kind']} · {p['topic']}")
            st.write(p["summary"])
            st.success("Research takeaway: " + p["takeaway"])
            st.markdown(f"[Open original publication]({p['url']})")
    st.divider()
    st.markdown("**Additional authoritative context**")
    st.markdown("- [WHO: Global antibiotic resistance surveillance report 2025](https://www.who.int/publications/i/item/9789240116337)")
    st.markdown("- [WHO: Global research agenda for antimicrobial resistance in human health](https://www.who.int/publications/i/item/9789240102309)")

elif page == "Data lab":
    st.subheader("Explore a demonstration dataset")
    st.warning("The values below are synthetic teaching examples created only to demonstrate interactive filtering and charting. They are NOT real hospital, country or WHO surveillance statistics and must not be cited as scientific findings.")
    organism = st.multiselect("Select organisms", DEMO_DATA["Organism"].unique().tolist(), default=DEMO_DATA["Organism"].unique().tolist())
    chart_data = DEMO_DATA[DEMO_DATA["Organism"].isin(organism)]
    if chart_data.empty:
        st.info("Choose at least one organism to display the chart.")
    else:
        fig = px.bar(
            chart_data,
            x="Organism",
            y="Illustrative percentage",
            color="Illustrative category",
            barmode="group",
            title="Synthetic example values for interactive exploration",
            hover_data={"Illustrative percentage": ":.0f"},
        )
        fig.update_layout(yaxis_title="Illustrative value (%)", xaxis_title="Example organism", legend_title="Example category")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(chart_data, use_container_width=True, hide_index=True)
    st.caption("In a real research project, replace this teaching dataset with a documented public dataset, record its provenance and licensing, and explain inclusion/exclusion criteria.")

elif page == "AI research assistant":
    st.subheader("AI research assistant")
    st.write("Use this space to refine a research question or understand the role of AI in AMR research. The assistant is educational, not clinical.")
    api_enabled = bool(get_secret("OPENAI_API_KEY"))
    if api_enabled:
        st.success("Optional language-model connection detected. Responses use the configured API and curated reference summaries.")
    else:
        st.info("Offline reference mode is active. Add an OpenAI API key to Streamlit secrets to enable generated answers; the app remains usable without one.")
    with st.form("research_question_form"):
        question = st.text_area(
            "Your research question",
            placeholder="Example: How can machine learning use bacterial genomic data to help predict antimicrobial resistance?",
            height=110,
        )
        submitted = st.form_submit_button("Explore question", type="primary")
    if submitted:
        if len(question.strip()) < 8:
            st.warning("Please enter a slightly more specific research question.")
        else:
            with st.spinner("Reviewing the curated research context..."):
                answer = ai_answer(question.strip())
            st.markdown(answer)
    st.markdown("**Try asking:**")
    examples = [
        "How can machine learning help predict antimicrobial resistance?",
        "How can AI identify antibiotic resistance genes from DNA data?",
        "What limitations should researchers consider when evaluating an AI model?",
    ]
    for example in examples:
        if st.button(example, key="example_" + str(examples.index(example))):
            st.session_state["suggested_question"] = example
            st.rerun()
    if st.session_state.get("suggested_question"):
        st.caption("Suggested question: " + st.session_state["suggested_question"])
        st.caption("Copy it into the question box above to explore it.")

elif page == "Workflow & methodology":
    st.subheader("How this project approaches the research problem")
    st.markdown(
        """
        **Research question**  
        How can AI and machine learning methods support antimicrobial-resistance research, and what limitations must be addressed before their outputs can be trusted?

        **Workflow**
        1. Define the scientific problem: antimicrobial resistance creates a need for better surveillance, prediction and antimicrobial discovery.
        2. Search the literature: identify reviews, systematic reviews and benchmarking studies from scientific journals and authoritative organizations.
        3. Extract themes: genomic analysis, resistance-gene identification, prediction, surveillance and drug discovery.
        4. Compare evidence: examine study design, dataset scope, performance variation, bias and external validation.
        5. Build an interactive learning tool: provide a searchable reference library, a demonstration chart and a question-exploration interface.
        6. State limitations: distinguish synthetic demonstration data from real evidence; avoid clinical decision-making claims.

        **How AI tools support the workflow**  
        AI coding assistants can help scaffold Python code, explain errors, suggest interface improvements and support iterative testing. The developer remains responsible for checking the code, validating scientific statements and citing original sources.

        **Evaluation checklist**
        - Can a user navigate each section?
        - Do filters and charts respond to user input?
        - Are references linked to original publications?
        - Are synthetic data and limitations clearly disclosed?
        - Does the app avoid patient-specific treatment recommendations?
        """
    )
    st.subheader("References")
    for p in PAPERS:
        st.markdown(f"- {p['authors']} ({p['year']}). *{p['title']}*. {p['journal']}. [{p['doi']}]({p['url']})")
    st.markdown("- World Health Organization. (2025). *Global antibiotic resistance surveillance report 2025*. [WHO publication](https://www.who.int/publications/i/item/9789240116337).")
    st.markdown("- World Health Organization. (2025). *Global research agenda for antimicrobial resistance in human health*. [WHO publication](https://www.who.int/publications/i/item/9789240102309).")

st.divider()
st.caption("BioAI Research Lab · Educational prototype · Not for diagnosis, prescribing or patient-care decisions")
