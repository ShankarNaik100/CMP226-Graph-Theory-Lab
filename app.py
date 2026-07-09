import streamlit as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import io, contextlib, os, base64, builtins

st.set_page_config(
    page_title="CMP226 – Graph Theory Lab",
    page_icon="🕸️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR  = os.path.dirname(os.path.abspath(__file__))
EXPT_DIR  = os.path.join(BASE_DIR, "experiments")
LOGO_PATH = os.path.join(BASE_DIR, "gec_logo.png")

def get_logo_b64():
    try:
        with open(LOGO_PATH, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except Exception:
        return ""

LOGO_B64 = get_logo_b64()

EXPERIMENTS = [
    {
        "num": 1,
        "title": "Types of Graphs",
        "theory": (
            "A <b>Graph</b> G = (V, E) consists of vertices V and edges E. "
            "Key types: "
            "<b>Null Graph</b> – vertices with no edges (degree 0 for all); "
            "<b>Complete Graph K<sub>n</sub></b> – every pair of vertices is adjacent, n(n−1)/2 edges; "
            "<b>Path Graph P<sub>n</sub></b> – vertices in a linear chain; "
            "<b>Complete Bipartite K<sub>m,n</sub></b> – two disjoint vertex sets, all cross-edges present; "
            "<b>Cycle Graph C<sub>n</sub></b> – all vertices have degree 2 forming a ring; "
            "<b>Wheel Graph W<sub>n</sub></b> – cycle plus a central hub connected to every cycle vertex."
        ),
        "conclusion": (
            "Basic graphs such as null graph, complete graph, cycle graph, path graph, complete bipartite graph, and wheel graph were successfully implemented and visualized using Python and NetworkX without using built-in graph generation functions."
        ),
        "files": [("single", "expt1.py", None)],
    },
    {
        "num": 2,
        "title": "Graph Isomorphism",
        "theory": (
            "Two graphs G₁ and G₂ are <b>isomorphic</b> (G₁ ≅ G₂) if a bijection f: V(G₁) → V(G₂) "
            "preserves adjacency. Necessary conditions: equal |V|, |E|, and sorted degree sequences. "
            "NetworkX uses the <b>VF2 algorithm</b>. "
            "Isomorphic graphs are structurally identical regardless of labelling."
        ),
        "conclusion": (
            "Graph isomorphism verification in order to compare structural equivalence "
            "between the graph was successfully implemented."
        ),
        "files": [
            ("using",   "expt2(using).py",        None),
            ("without", "expt2(without_using).py", None),
        ],
    },
    {
        "num": 3,
        "title": "Subgraphs",
        "theory": (
            "A <b>subgraph</b> H of G satisfies V(H) ⊆ V(G) and E(H) ⊆ E(G). "
            "<b>Spanning Subgraph</b>: retains all vertices, subset of edges. "
            "<b>Vertex-Induced Subgraph G[S]</b>: all edges with both endpoints in S. "
            "<b>Edge-Induced Subgraph G[F]</b>: a set of edges and only their incident vertices."
        ),
        "conclusion": (
            "Generations of various subgraphs such as induced subgraph, spanning subgraph "
            "and edge deleted subgraph was successfully implemented."
        ),
        "files": [
            ("using",   "expt03(using).py",        None),
            ("without", "expt03(without_using).py", None),
        ],
    },
    {
        "num": 4,
        "title": "Havel-Hakimi Algorithm",
        "theory": (
            "A sequence is <b>graphical</b> if it is the degree sequence of a simple undirected graph. "
            "<b>Havel-Hakimi</b>: sort descending d₁ ≥ d₂ ≥ … ≥ dₙ; subtract 1 from the next d₁ entries "
            "and remove d₁; repeat. If any value goes negative → not graphical. All zeros → graphical."
        ),
        "conclusion": (
            "Construction of a graph corresponding to a given degree sequence using "
            "the Havel–Hakimi method was successfully implemented."
        ),
        "files": [
            ("using",   "expt04(using).py",        "3 3 2 2 2 2"),
            ("without", "expt04(without_using).py", "3 3 2 2 2 2"),
        ],
        "has_input": True,
    },
    {
        "num": 5,
        "title": "Line Graph",
        "theory": (
            "The <b>Line Graph L(G)</b>: each edge of G becomes a vertex in L(G); "
            "two vertices in L(G) are adjacent iff their edges share an endpoint in G. "
            "If G has m edges, L(G) has m vertices. "
            "<b>Whitney's Theorem</b>: L(G₁) ≅ L(G₂) implies G₁ ≅ G₂ (except K₃ vs K₁,₃)."
        ),
        "conclusion": (
            "Conversion of the original graph into line graph where each edge of the original graph "
            "becomes a vertex in the new graph and adjacency defined by shared end points in the "
            "original graph was successfully implemented."
        ),
        "files": [
            ("using",   "expt05(using).py",        None),
            ("without", "expt05(without_using).py", None),
        ],
    },
    {
        "num": 6,
        "title": "Minimum Spanning Tree — Kruskal's Algorithm",
        "theory": (
            "An <b>MST</b> spans all vertices with minimum total weight. "
            "<b>Kruskal's Algorithm</b>: sort edges ascending; greedily add each if it creates no cycle "
            "(Union-Find). <b>Cut Property</b> guarantees correctness. Time complexity: O(E log E)."
        ),
        "conclusion": (
            "Kruskal's Algorithm to generate the minimum spanning tree ensuring all vertices are "
            "connected with minimum possible edge weight and without cycle, was successfully implemented."
        ),
        "files": [
            ("using",   "expt06(using).py",        None),
            ("without", "expt06(without_using).py", None),
        ],
    },
    {
        "num": 7,
        "title": "Shortest Path — Dijkstra's Algorithm",
        "theory": (
            "<b>Dijkstra's Algorithm</b> finds shortest paths from a source in a non-negative-weight graph. "
            "Maintains dist[] = ∞ (0 for source); repeatedly relaxes neighbours of the minimum-dist "
            "unvisited vertex. Complexity: O(V²) array / O((V+E) log V) heap. "
            "Fails with negative weights — use Bellman-Ford instead."
        ),
        "conclusion": (
            "Shortest Path Algorithm in order to compute the shortest path between two vertices "
            "in a weighted graph was successfully implemented."
        ),
        "files": [
            ("using",   "expt07(using).py",        None),
            ("without", "expt07(without_using).py", None),
        ],
    },
    {
        "num": 8,
        "title": "Walks, Trails, and Paths",
        "theory": (
            "<b>Walk</b>: sequence of vertices connected by edges; edges and vertices may repeat. "
            "<b>Trail</b>: walk with no repeated edges. "
            "<b>Path</b>: walk with no repeated vertices (implies no repeated edges). "
            "Closed versions: circuit (trail), cycle (path). Hierarchy: Paths ⊂ Trails ⊂ Walks."
        ),
        "conclusion": (
            "Generation of closed walks, trails and paths in a connected graph "
            "was successfully implemented."
        ),
        "files": [
            ("using",   "expt08(using).py",        None),
            ("without", "expt08(without_using).py", None),
        ],
    },
    {
        "num": 9,
        "title": "Eulerian Circuit",
        "theory": (
            "An <b>Eulerian Circuit</b> traverses every edge exactly once and returns to start. "
            "<b>Euler's Theorem</b>: connected graph has an Eulerian circuit iff every vertex has even degree. "
            "2 odd-degree vertices → Eulerian path only. "
            "<b>Hierholzer's Algorithm</b> finds the circuit in O(E)."
        ),
        "conclusion": (
            "An algorithm that checks for the existence of an Eulerian circuit and constructs a circuit "
            "that traverses every edge of the graph exactly once was successfully implemented."
        ),
        "files": [
            ("using",   "expt09(using).py",        None),
            ("without", "expt09(without_using).py", None),
        ],
    },
    {
        "num": 10,
        "title": "Hamiltonian Circuit",
        "theory": (
            "A <b>Hamiltonian Circuit</b> visits every vertex exactly once and returns to start. "
            "Detecting one is <b>NP-complete</b>. "
            "<b>Ore's Theorem</b>: deg(u)+deg(v) ≥ n for all non-adjacent pairs → Hamiltonian circuit. "
            "<b>Dirac's Theorem</b>: min-degree ≥ n/2 → Hamiltonian circuit. Found via backtracking DFS."
        ),
        "conclusion": (
            "An algorithm that determines whether a graph contains a Hamiltonian circuit that is a cycle that visits every vertex exactly once except the starting vertex was successfully implemented."
        ),
        "files": [
            ("using",   "expt10(using).py",        None),
            ("without", "expt10(without_using).py", None),
        ],
    },
    {
        "num": 11,
        "title": "Graph Coloring & Sudoku",
        "theory": (
            "<b>Graph Coloring</b>: assign colors to vertices so no two adjacent vertices share a color. "
            "<b>Chromatic Number χ(G)</b>: minimum colors needed (NP-hard to compute). "
            "<b>Greedy Coloring</b>: assign smallest available color per vertex; uses ≤ Δ(G)+1 colors. "
            "<b>Sudoku as Graph Coloring</b>: each cell is a vertex; row/col/box constraints are edges. "
            "<b>Four Color Theorem</b>: every planar graph is 4-colorable."
        ),
        "conclusion": (
            "An algorithm that assigns colour to the vertices such that no two adjacent vertices share "
            "the same color with minimum chromatic number was successfully implemented."
        ),
        "files": [
            ("graph_using",    "expt11(using).py",               None),
            ("graph_without",  "expt11(without_using).py",        None),
            ("sudoku_using",   "expt11(sudoku_using).py",         None),
            ("sudoku_without", "expt11(sudoku_without_using).py", None),
        ],
    },
]

TAB_LABELS = {
    "single":         "▶ Run",
    "using":          "🔵 Using NetworkX",
    "without":        "🟢 Without NetworkX",
    "graph_using":    "🔵 Graph Coloring (NetworkX)",
    "graph_without":  "🟢 Graph Coloring (Manual)",
    "sudoku_using":   "🟣 Sudoku (NetworkX)",
    "sudoku_without": "🟠 Sudoku (Manual)",
}

HEADER_H = 100   # px  (approx rendered header height)
NAVBAR_H = 46    # px  (approx navbar height)
TOTAL_TOP = HEADER_H + NAVBAR_H

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

*, *::before, *::after {{
    font-family: 'Inter', sans-serif;
    box-sizing: border-box;
}}

/* Hide Streamlit chrome */
#MainMenu, footer, header {{ visibility: hidden !important; }}
section[data-testid="stSidebar"] {{ display: none !important; }}

/* ─── MAIN CONTENT: push down so fixed header doesn't overlap ─── */
.main .block-container {{
    padding-top: {TOTAL_TOP + 12}px !important;
    padding-bottom: 80px !important;
    max-width: 100% !important;
}}

/* ─── FIXED HEADER ─── */
.app-header {{
    position: fixed;
    top: 0; left: 0; right: 0;
    height: {HEADER_H}px;
    z-index: 99999;
    background: linear-gradient(135deg, #0d1b4b 0%, #1a237e 50%, #1565c0 100%);
    border-bottom: 3px solid #ffd600;
    box-shadow: 0 4px 24px rgba(0,0,0,0.55);
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 18px;
    padding: 0 32px;
}}
.header-logo {{
    width: 72px; height: 72px;
    object-fit: contain;
    background: white;
    border-radius: 50%;
    padding: 4px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.4);
    flex-shrink: 0;
}}
.header-subject {{
    font-size: 1.45rem;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.25;
    text-align: center;
}}

/* ─── FIXED NAVBAR (sits just below header) ─── */
div[data-testid="stHorizontalBlock"] {{
    position: fixed !important;
    top: {HEADER_H}px !important;
    left: 0 !important; right: 0 !important;
    z-index: 99998 !important;
    background: #0a1628 !important;
    border-bottom: 2px solid #1e3a5f !important;
    padding: 0 4px !important;
    margin: 0 !important;
    flex-wrap: nowrap !important;
    overflow-x: auto !important;
    gap: 2px !important;
}}
div[data-testid="stHorizontalBlock"]::-webkit-scrollbar {{ height: 3px; }}
div[data-testid="stHorizontalBlock"]::-webkit-scrollbar-thumb {{ background: #1565c0; }}

div[data-testid="stHorizontalBlock"] > div {{
    flex: 1 1 0;
    min-width: 0;
}}
div[data-testid="stHorizontalBlock"] .stButton > button {{
    background: transparent !important;
    color: #94a3b8 !important;
    border: none !important;
    border-bottom: 3px solid transparent !important;
    border-radius: 0 !important;
    padding: 10px 4px !important;
    font-size: 0.74rem !important;
    font-weight: 600 !important;
    width: 100% !important;
    box-shadow: none !important;
    white-space: nowrap;
    transition: color 0.15s, border-bottom 0.15s;
}}
div[data-testid="stHorizontalBlock"] .stButton > button:hover {{
    color: #60a5fa !important;
    border-bottom: 3px solid #3b82f6 !important;
    background: rgba(96,165,250,0.06) !important;
    transform: none !important;
}}

/* ─── CONTENT ─── */
.content-wrap {{
    max-width: 1280px;
    margin: 0 auto;
    padding: 20px 28px 90px 28px;
}}

/* Experiment title bar */
.exp-title-bar {{
    background: linear-gradient(135deg, #0d47a1, #1565c0);
    border-radius: 12px;
    padding: 16px 24px;
    margin-bottom: 20px;
    border-left: 5px solid #ffd600;
    box-shadow: 0 4px 14px rgba(13,71,161,0.35);
}}
.exp-badge {{ font-size: 0.68rem; font-weight: 700; color: #ffd600; letter-spacing: 2px; text-transform: uppercase; }}
.exp-name  {{ font-size: 1.4rem; font-weight: 800; color: #fff; margin-top: 3px; }}

/* Section headers */
.sec-hdr {{
    display: flex; align-items: center; gap: 10px;
    font-size: 0.87rem; font-weight: 700; color: #60a5fa;
    border-bottom: 2px solid rgba(96,165,250,0.18);
    padding-bottom: 7px; margin: 20px 0 12px 0;
    text-transform: uppercase; letter-spacing: 1px;
}}

/* Theory box */
.theory-box {{
    background: rgba(13,71,161,0.10);
    border: 1px solid rgba(96,165,250,0.22);
    border-left: 4px solid #2196f3;
    padding: 16px 20px; border-radius: 10px;
    line-height: 1.85; font-size: 0.93rem; color: #cbd5e1;
}}
.theory-box b {{ color: #93c5fd; }}

/* Conclusion box */
.conclusion-box {{
    background: rgba(5,150,105,0.08);
    border: 1px solid rgba(52,211,153,0.22);
    border-left: 4px solid #10b981;
    padding: 16px 20px; border-radius: 10px;
    line-height: 1.85; font-size: 0.93rem; color: #cbd5e1;
}}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{ gap: 4px; background: transparent; }}
.stTabs [data-baseweb="tab"] {{
    background: rgba(255,255,255,0.04);
    border-radius: 8px 8px 0 0;
    border: 1px solid rgba(255,255,255,0.07);
    color: #94a3b8; font-weight: 600;
    padding: 8px 18px; font-size: 0.83rem;
}}
.stTabs [aria-selected="true"] {{
    background: linear-gradient(90deg, #1565c0, #0d47a1) !important;
    color: #ffd600 !important;
    border-color: #ffd600 !important;
}}

/* Run buttons (inside tab/vertical content only) */
div[data-testid="stVerticalBlock"] .stButton > button,
div[data-testid="stTabsContent"] .stButton > button {{
    background: linear-gradient(90deg, #1565c0, #0d47a1) !important;
    color: #ffd600 !important;
    border: 1px solid #ffd600 !important;
    border-radius: 8px !important;
    padding: 9px 24px !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    box-shadow: 0 4px 12px rgba(13,71,161,0.35) !important;
    transition: transform 0.2s, box-shadow 0.2s !important;
}}
div[data-testid="stVerticalBlock"] .stButton > button:hover,
div[data-testid="stTabsContent"] .stButton > button:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 7px 20px rgba(13,71,161,0.55) !important;
}}

/* Output label */
.out-lbl {{
    font-size: 0.72rem; font-weight: 700; color: #64748b;
    text-transform: uppercase; letter-spacing: 1.5px; margin: 12px 0 4px;
}}

/* ─── FIXED FOOTER ─── */
.app-footer {{
    position: fixed;
    bottom: 0; left: 0; right: 0;
    z-index: 99997;
    background: linear-gradient(90deg, #0a1628, #1a237e, #0a1628);
    border-top: 2px solid #ffd600;
    padding: 11px 40px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}}
.f-left  {{ font-size: 1.05rem; font-weight: 700; color: #f1f5f9; text-align: left; }}
.f-mid   {{ font-size: 1.05rem; font-weight: 700; color: #ffd600; text-align: center; }}
.f-right {{ font-size: 1.05rem; font-weight: 700; color: #f1f5f9; text-align: right; }}

pre {{ font-size: 0.8rem !important; }}
.stCodeBlock {{ border-radius: 8px !important; }}
.stAlert {{ border-radius: 8px !important; }}
</style>
""", unsafe_allow_html=True)


def sec(icon, title):
    st.markdown(
        f'<div class="sec-hdr"><span>{icon}</span><span>{title}</span></div>',
        unsafe_allow_html=True,
    )

def show_output(text):
    if text.strip():
        st.markdown('<div class="out-lbl">📤 Console Output</div>', unsafe_allow_html=True)
        st.code(text, language="text")

def read_code(filename):
    path = os.path.join(EXPT_DIR, filename)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"# File not found: {filename}"

def run_experiment(filename, degree_seq_str=None):
    path = os.path.join(EXPT_DIR, filename)
    if not os.path.exists(path):
        st.error(f"File not found: {filename}")
        return

    code = read_code(filename)

    captured_figs = []
    original_show = plt.show
    def streamlit_show(*args, **kwargs):
        for n in plt.get_fignums():
            captured_figs.append(plt.figure(n))
        plt.close("all")
    plt.show = streamlit_show

    default_input = degree_seq_str if degree_seq_str else "3 3 2 2 2 2"
    original_input = builtins.input
    builtins.input = lambda prompt="": default_input

    stdout_buf = io.StringIO()
    stderr_buf = io.StringIO()

    try:
        with contextlib.redirect_stdout(stdout_buf), contextlib.redirect_stderr(stderr_buf):
            exec(compile(code, path, "exec"), {"__name__": "__main__", "__file__": path})
    except SystemExit:
        pass
    except Exception as e:
        st.error(f"❌ Runtime error: {e}")
    finally:
        plt.show = original_show
        builtins.input = original_input

    for fig in captured_figs:
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    for n in plt.get_fignums():
        fig = plt.figure(n)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    show_output(stdout_buf.getvalue())
    if stderr_buf.getvalue().strip():
        st.warning(f"⚠️ Stderr:\n{stderr_buf.getvalue()}")


def main():
    if "exp_idx" not in st.session_state:
        st.session_state.exp_idx = 0

    # ── FIXED HEADER ──
    logo_html = (
        f'<img class="header-logo" src="data:image/png;base64,{LOGO_B64}" alt="GEC"/>'
        if LOGO_B64
        else '<div style="width:72px;height:72px;background:#ffd600;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;color:#0d1b4b;">GEC</div>'
    )
    st.markdown(f"""
    <div class="app-header">
        {logo_html}
        <div class="header-subject">CMP226 Graph Theory and Combinatorics Lab</div>
    </div>
    """, unsafe_allow_html=True)

    # ── FIXED NAVBAR (11 buttons in one row) ──
    cols = st.columns(11)
    for i, col in enumerate(cols):
        with col:
            if st.button(f"Exp {EXPERIMENTS[i]['num']:02d}", key=f"nav_{i}", use_container_width=True):
                st.session_state.exp_idx = i
                st.rerun()

    active = st.session_state.exp_idx
    exp = EXPERIMENTS[active]
    num = exp["num"]

    # ── CONTENT ──
    st.markdown('<div class="content-wrap">', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="exp-title-bar">
        <div class="exp-badge">EXPERIMENT {num} OF 11</div>
        <div class="exp-name">{exp['title']}</div>
    </div>
    """, unsafe_allow_html=True)

    sec("📖", "Theory")
    st.markdown(f'<div class="theory-box">{exp["theory"]}</div>', unsafe_allow_html=True)

    sec("💻", "Source Code & Output")

    degree_seq = None
    if exp.get("has_input"):
        st.info("💡 Enter a space-separated degree sequence, then click Run.")
        degree_seq = st.text_input("Degree sequence:", value="3 3 2 2 2 2", key=f"deg_{num}")

    files = exp["files"]

    if len(files) == 1:
        variant, fname, _ = files[0]
        st.code(read_code(fname), language="python")
        if st.button("▶ Run Experiment", key=f"run_{num}_single"):
            with st.spinner("Running..."):
                run_experiment(fname, degree_seq)
    else:
        tab_labels = [TAB_LABELS.get(v, v) for v, _, _ in files]
        tabs = st.tabs(tab_labels)
        for tab, (variant, fname, default_inp) in zip(tabs, files):
            with tab:
                st.code(read_code(fname), language="python")
                if st.button("▶ Run", key=f"run_{num}_{variant}"):
                    with st.spinner("Running..."):
                        run_experiment(fname, degree_seq or default_inp)

    sec("✅", "Conclusion")
    st.markdown(f'<div class="conclusion-box">{exp["conclusion"]}</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # ── FIXED FOOTER ──
    st.markdown("""
    <div class="app-footer">
        <span class="f-left">Shankar Naik</span>
        <span class="f-mid">24B-CO-058</span>
        <span class="f-right">Semester 4</span>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
