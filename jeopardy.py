import streamlit as st
import pandas as pd
import time

# --- 1. SET PAGE TO WIDE MODE ---
st.set_page_config(layout="wide")

# --- 2. THE IRON-CLAD CENTERING & CINEMATIC TILE CSS ---
st.markdown("""
<style>
    .stApp { background-color: #000033; }
    
    /* Force the column containers to center everything inside them */
    [data-testid="column"] {
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: flex-start !important;
        text-align: center !important;
        padding: 0px 12px !important;
    }

    /* Category Headers: Centered and Powerful */
    h3 {
        color: #FFFFFF !important;
        text-transform: uppercase;
        font-family: 'Arial Narrow', sans-serif;
        font-weight: 900 !important;
        text-shadow: 2px 2px #000000;
        
        width: 100% !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        
        min-height: 80px !important; 
        font-size: 2.2rem !important; 
        line-height: 1.1;
        margin-bottom: 15px !important;
    }

    /* Wide Proportional Tiles */
    div.stButton > button {
        background-color: #060ce9 !important;
        color: #D4AF37 !important; 
        border: 2px solid #000000 !important;
        width: 100% !important;
        min-width: 200px !important; 
        height: 90px !important; 
        font-size: 45px !important; 
        font-family: 'Times New Roman', serif;
        font-weight: bold !important;
        border-radius: 0px !important;
        text-shadow: 3px 3px #000000;
        margin: 4px 0px !important;
    }
    
    .stButton > button:hover {
        border-color: #D4AF37 !important;
        transform: scale(1.02);
    }

    /* Disabled Tiles (Answered) */
    .stButton > button:disabled {
        background-color: #000055 !important;
        color: rgba(0,0,0,0) !important;
        border: 2px solid #000000 !important;
    }

    /* Tabs and UI Clean-up */
    .stTabs [data-baseweb="tab-list"] { background-color: #060ce9; padding: 5px; }
    .stTabs [data-baseweb="tab"] { color: white !important; font-weight: bold; }

    #MainMenu, footer, header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- 3. Load Tech Edition Data ---
@st.cache_data
def load_data():
    return pd.DataFrame([
        # Computer Hardware
        {"Category": "Computer Hardware", "Points": 100, "Question": "This part is commonly refered to as the heart of a computer.", "Answer": "CPU"},
        {"Category": "Computer Hardware", "Points": 200, "Question": "This is an incredibly expensive part required on most gaming computers.", "Answer": "GPU / Graphics Card"},
        {"Category": "Computer Hardware", "Points": 300, "Question": "This is commonly known as memory in a computer.", "Answer": "RAM"},
        {"Category": "Computer Hardware", "Points": 400, "Question": "The term for modern storage in a computer.", "Answer": "SSD"},
        {"Category": "Computer Hardware", "Points": 500, "Question": "What is the base plate of most computers?", "Answer": "Motherboard"},
        # Os Systems
        {"Category": "Os Systems", "Points": 100, "Question": "The acronym os stands for?", "Answer": "Operating System"},
        {"Category": "Os Systems", "Points": 200, "Question": "The most common os in the world.", "Answer": "Android"},
        {"Category": "Os Systems", "Points": 300, "Question": "The latest version of windows.", "Answer": "Windows 11"},
        {"Category": "Os Systems", "Points": 400, "Question": "Apple's os name. (computer only)", "Answer": "macOS"},
        {"Category": "Os Systems", "Points": 500, "Question": "What language is linux made in?", "Answer": "C"},
        # Computer User
        {"Category": "Computer User", "Points": 100, "Question": "What is the shortcut function for copy and paste?", "Answer": "Ctrl/Cmd+C and Ctrl/Cmd+V"},
        {"Category": "Computer User", "Points": 200, "Question": "What is the shortcut function for fullscreen?", "Answer": "F11"},
        {"Category": "Computer User", "Points": 300, "Question": "What is the shortcut function for a screenshot?", "Answer": "Print Screen/Cmd 4"},
        {"Category": "Computer User", "Points": 400, "Question": "What is the function for screen recording?", "Answer": "Windows + Alt + R/Cmd 5"},
        {"Category": "Computer User", "Points": 500, "Question": "Shortcut for Terminal.", "Answer": "Ctrl + Alt + T"},
        # Computer Ports
        {"Category": "Computer Ports", "Points": 100, "Question": "Generally a port that connects external displays.", "Answer": "HDMI"},
        {"Category": "Computer Ports", "Points": 200, "Question": "A port that recieves electrical charge.", "Answer": "USB-C / Power Port"},
        {"Category": "Computer Ports", "Points": 300, "Question": "Port(s) that connects appliances.", "Answer": "USB"},
        {"Category": "Computer Ports", "Points": 400, "Question": "What is a SD port?", "Answer": "Secure Digital card reader"},
        {"Category": "Computer Ports", "Points": 500, "Question": "What does a thunderport do?", "Answer": "High-speed data transfer, video, and power"},
        # Hardware Integration
        {"Category": "Hardware Integration", "Points": 100, "Question": "What does a CPU do?", "Answer": "Processes instructions and performs calculations"},
        {"Category": "Hardware Integration", "Points": 200, "Question": "What does RAM do?", "Answer": "Temporarily stores data for quick access"},
        {"Category": "Hardware Integration", "Points": 300, "Question": "Where is the GPU on non gaming laptops?", "Answer": "Integrated into the CPU"},
        {"Category": "Hardware Integration", "Points": 400, "Question": "Why is a motherboard important?", "Answer": "Connects and allows communication between all components"},
        {"Category": "Hardware Integration", "Points": 500, "Question": "What is a CPU core?", "Answer": "An individual processing unit within the CPU"}
    ])

df = load_data()
categories = df['Category'].unique()

# --- 4. Session State ---
if "players" not in st.session_state:
    st.session_state.update({
        "players": {}, "answered": [], "current_q": None, 
        "show_answer": False, "final_triggered": False, 
        "final_q_revealed": False, "final_a_revealed": False, "winner": None
    })

# --- 5. Sidebar ---
with st.sidebar:
    st.title("Host Admin")
    new_p = st.text_input("Player Name")
    if st.button("Add Player") and new_p:
        st.session_state.players[new_p] = 0
        st.rerun()
    st.divider()
    if not st.session_state.final_triggered:
        if st.button("🔥 FINAL JEOPARDY", type="primary"):
            st.session_state.final_triggered = True
            st.rerun()
    else:
        if st.button("↩️ BOARD"):
            st.session_state.final_triggered = False
            st.session_state.final_q_revealed = False
            st.session_state.final_a_revealed = False
            st.rerun()
    if st.button("Reset All"):
        st.session_state.clear()
        st.rerun()

# --- 6. Main UI ---
tab1, tab2 = st.tabs(["🎮 GAME BOARD", "🏆 LEADERBOARD"])

with tab1:
    if st.session_state.winner:
        st.balloons()
        st.title(f"🥇 THE WINNER IS {st.session_state.winner.upper()}!")
        if st.button("Back to Game"):
            st.session_state.winner = None
            st.rerun()

    elif st.session_state.final_triggered:
        st.title("🏆 FINAL JEOPARDY")
        if not st.session_state.final_q_revealed:
            if st.button("REVEAL FINAL QUESTION", use_container_width=True):
                st.session_state.final_q_revealed = True
                st.rerun()
        if st.session_state.final_q_revealed:
            st.warning("### What are all the components in a modern computer?")
            if not st.session_state.final_a_revealed:
                if st.button("REVEAL FINAL ANSWER"):
                    st.session_state.final_a_revealed = True
                    st.rerun()
            if st.session_state.final_a_revealed:
                st.success("### Answer: Motherboard, CPU, RAM, Storage, GPU, Power Supply, Case, Cooling")
                st.balloons()
    
    elif st.session_state.current_q is None:
        cols = st.columns(len(categories))
        for i, cat in enumerate(categories):
            with cols[i]:
                st.markdown(f"### {cat}")
                cat_qs = df[df['Category'] == cat].sort_values('Points')
                for _, row in cat_qs.iterrows():
                    q_id = f"{cat}-{row['Points']}"
                    if q_id in st.session_state.answered:
                        st.button("", key=q_id, disabled=True)
                    else:
                        if st.button(f"${row['Points']}", key=q_id):
                            st.session_state.current_q = row
                            st.rerun()
    else:
        q = st.session_state.current_q
        st.info(f"{q['Category']} - ${q['Points']}")
        st.markdown(f"## {q['Question']}")
        
        if not st.session_state.show_answer:
            if st.button("REVEAL ANSWER", use_container_width=True):
                st.session_state.show_answer = True
                st.rerun()
        else:
            st.success(f"### {q['Answer']}")
            st.write("---")
            st.write("### Assign Points")
            
            if not st.session_state.players:
                st.error("No players found! Add them in the sidebar.")
            else:
                p_names = list(st.session_state.players.keys())
                p_cols = st.columns(len(p_names))
                for i, name in enumerate(p_names):
                    with p_cols[i]:
                        st.markdown(f"<p style='color:#FFCC00; text-align:center; font-weight:bold; font-size:20px;'>{name}</p>", unsafe_allow_html=True)
                        col_correct, col_wrong = st.columns(2)
                        if col_correct.button("✅", key=f"c_{name}"):
                            st.session_state.players[name] += q['Points']
                            st.balloons()
                            time.sleep(1) 
                            st.session_state.answered.append(f"{q['Category']}-{q['Points']}")
                            st.session_state.current_q, st.session_state.show_answer = None, False
                            st.rerun()
                        if col_wrong.button("❌", key=f"w_{name}"):
                            st.session_state.players[name] -= q['Points']
                            st.snow()
                            time.sleep(1)
                            st.rerun()
            
            if st.button("Skip Question", use_container_width=True):
                st.session_state.answered.append(f"{q['Category']}-{q['Points']}")
                st.session_state.current_q, st.session_state.show_answer = None, False
                st.rerun()

with tab2:
    st.header("Current Rankings")
    if st.session_state.players:
        sorted_p = dict(sorted(st.session_state.players.items(), key=lambda item: item[1], reverse=True))
        for name, score in sorted_p.items():
            c1, c2, c3, c4, c5 = st.columns([2, 1, 1, 1, 1.5])
            c1.markdown(f"## {name}")
            c2.markdown(f"## ${score}")
            if c3.button("+$100", key=f"add_{name}"): st.session_state.players[name] += 100; st.rerun()
            if c4.button("-$100", key=f"sub_{name}"): st.session_state.players[name] -= 100; st.rerun()
            if c5.button("🏆 WINNER", key=f"win_{name}"):
                st.session_state.winner = name
                st.rerun()
            st.divider()
    else:
        st.info("Add players in the sidebar.")