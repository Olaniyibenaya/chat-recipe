import streamlit as st
from tools import process_message

st.set_page_config(
    page_title="ChatRecipe AI",
    page_icon="🍳",
    layout="wide"
)

# ─────────────────────────────────────────────
# CUSTOM CSS — This is what makes it beautiful
# ─────────────────────────────────────────────
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

    /* Global */
    * { font-family: 'Plus Jakarta Sans', sans-serif; }
    
    /* Dark background */
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
        min-height: 100vh;
    }

    /* Hide streamlit default elements */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding: 2rem 3rem; max-width: 1200px; }

    /* Hero section */
    .hero {
        text-align: center;
        padding: 3rem 0 2rem 0;
    }
    .hero-title {
        font-size: 4rem;
        font-weight: 700;
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 50%, #fda085 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        line-height: 1.1;
    }
    .hero-subtitle {
        color: #8892b0;
        font-size: 1.2rem;
        margin-top: 0.5rem;
        font-weight: 300;
    }

    /* Tool badge */
    .tool-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
        text-transform: uppercase;
    }

    /* Chat messages */
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 20px 20px 4px 20px;
        margin: 0.5rem 0;
        max-width: 80%;
        margin-left: auto;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        font-size: 0.95rem;
    }
    .assistant-message {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        color: #ccd6f6;
        padding: 1.5rem;
        border-radius: 20px 20px 20px 4px;
        margin: 0.5rem 0;
        max-width: 85%;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        backdrop-filter: blur(10px);
        font-size: 0.95rem;
        line-height: 1.7;
    }

    /* Quick action buttons */
    .stButton button {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        color: #ccd6f6 !important;
        border-radius: 12px !important;
        padding: 0.6rem 1rem !important;
        font-size: 0.85rem !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }
    .stButton button:hover {
        background: rgba(102, 126, 234, 0.2) !important;
        border-color: #667eea !important;
        color: white !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3) !important;
    }

    /* Chat input */
    .stChatInput {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 16px !important;
    }
    .stChatInput input {
        color: white !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: rgba(15, 15, 26, 0.95) !important;
        border-right: 1px solid rgba(255,255,255,0.08) !important;
    }
    [data-testid="stSidebar"] * {
        color: #8892b0 !important;
    }

    /* Stats cards */
    .stat-card {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 1.2rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    .stat-card:hover {
        background: rgba(102, 126, 234, 0.1);
        border-color: rgba(102, 126, 234, 0.3);
        transform: translateY(-3px);
    }
    .stat-number {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #f093fb, #f5576c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .stat-label {
        color: #8892b0;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 0.2rem;
    }

    /* Section labels */
    .section-label {
        color: #8892b0;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-weight: 600;
        margin-bottom: 0.8rem;
    }

    /* Divider */
    .custom-divider {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        margin: 1.5rem 0;
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: #f093fb !important;
    }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 4px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb {
        background: rgba(102, 126, 234, 0.5);
        border-radius: 2px;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "recipe_count" not in st.session_state:
    st.session_state.recipe_count = 0
if "substitute_count" not in st.session_state:
    st.session_state.substitute_count = 0
if "chat_count" not in st.session_state:
    st.session_state.chat_count = 0

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0;'>
        <div style='font-size: 2.5rem;'>🍳</div>
        <div style='font-size: 1.1rem; font-weight: 700; 
             background: linear-gradient(135deg, #f093fb, #f5576c);
             -webkit-background-clip: text;
             -webkit-text-fill-color: transparent;'>
            ChatRecipe AI
        </div>
        <div style='font-size: 0.75rem; color: #8892b0; margin-top: 0.2rem;'>
            Powered by Groq LLaMA
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08);'>", unsafe_allow_html=True)

    # Stats
    st.markdown("<div class='section-label'>Session Stats</div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
        <div class='stat-card'>
            <div class='stat-number'>{st.session_state.recipe_count}</div>
            <div class='stat-label'>Recipes</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class='stat-card'>
            <div class='stat-number'>{st.session_state.substitute_count}</div>
            <div class='stat-label'>Subs</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class='stat-card'>
            <div class='stat-number'>{st.session_state.chat_count}</div>
            <div class='stat-label'>Chats</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 1.5rem 0;'>", unsafe_allow_html=True)

    # How it works
    st.markdown("<div class='section-label'>AI Tools Available</div>", unsafe_allow_html=True)
    st.markdown("""
    <div style='display: flex; flex-direction: column; gap: 0.8rem;'>
        <div style='background: rgba(240,147,251,0.1); border: 1px solid rgba(240,147,251,0.2); 
                    border-radius: 12px; padding: 0.8rem;'>
            <div style='color: #f093fb; font-weight: 600; font-size: 0.85rem;'>🍽️ Recipe Generator</div>
            <div style='color: #8892b0; font-size: 0.75rem; margin-top: 0.2rem;'>
                Creates full recipes with ingredients and steps
            </div>
        </div>
        <div style='background: rgba(245,87,108,0.1); border: 1px solid rgba(245,87,108,0.2);
                    border-radius: 12px; padding: 0.8rem;'>
            <div style='color: #f5576c; font-weight: 600; font-size: 0.85rem;'>🔄 Ingredient Substitute</div>
            <div style='color: #8892b0; font-size: 0.75rem; margin-top: 0.2rem;'>
                Finds alternatives for any ingredient
            </div>
        </div>
        <div style='background: rgba(102,126,234,0.1); border: 1px solid rgba(102,126,234,0.2);
                    border-radius: 12px; padding: 0.8rem;'>
            <div style='color: #667eea; font-weight: 600; font-size: 0.85rem;'>💬 Cooking Assistant</div>
            <div style='color: #8892b0; font-size: 0.75rem; margin-top: 0.2rem;'>
                Answers any cooking question
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 1.5rem 0;'>", unsafe_allow_html=True)

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.session_state.recipe_count = 0
        st.session_state.substitute_count = 0
        st.session_state.chat_count = 0
        st.rerun()

# ─────────────────────────────────────────────
# MAIN AREA
# ─────────────────────────────────────────────

# Hero
st.markdown("""
<div class='hero'>
    <div class='hero-title'>ChatRecipe AI</div>
    <div class='hero-subtitle'>
        Your intelligent cooking companion — recipes, substitutes & culinary expertise
    </div>
</div>
""", unsafe_allow_html=True)

# Quick actions
if not st.session_state.messages:
    st.markdown("<div class='section-label' style='text-align:center;'>Quick Actions</div>",
                unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    quick_actions = [
        ("🍝", "Vegan pasta recipe"),
        ("🍗", "Easy chicken dinner"),
        ("🥚", "Substitute for eggs"),
        ("🌶️", "Reduce spiciness tips"),
    ]
    for col, (emoji, text) in zip([col1, col2, col3, col4], quick_actions):
        with col:
            if st.button(f"{emoji} {text}"):
                st.session_state.quick = text

# Display chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f"""
        <div class='user-message'>{message['content']}</div>
        """, unsafe_allow_html=True)
    else:
        tool_color = {
            "Recipe Generator": "#f093fb",
            "Ingredient Substitute": "#f5576c",
            "Cooking Assistant": "#667eea"
        }.get(message.get("tool_used", ""), "#667eea")

        st.markdown(f"""
        <div class='assistant-message'>
            <div style='color: {tool_color}; font-size: 0.7rem; font-weight: 700;
                        text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.8rem;'>
                🔧 {message.get('tool_used', 'Assistant')}
            </div>
            {message['content'].replace(chr(10), '<br>')}
        </div>
        """, unsafe_allow_html=True)

# Handle quick action
quick_input = st.session_state.get("quick", "")
if quick_input:
    st.session_state.quick = ""

# Chat input
user_input = st.chat_input("Ask me anything about cooking...")

if quick_input and not user_input:
    user_input = quick_input

if user_input:
    # Show user message
    st.markdown(f"""
    <div class='user-message'>{user_input}</div>
    """, unsafe_allow_html=True)

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.spinner(""):
        try:
            result = process_message(user_input)

            # Update stats
            if result["tool_used"] == "Recipe Generator":
                st.session_state.recipe_count += 1
            elif result["tool_used"] == "Ingredient Substitute":
                st.session_state.substitute_count += 1
            else:
                st.session_state.chat_count += 1

            tool_color = {
                "Recipe Generator": "#f093fb",
                "Ingredient Substitute": "#f5576c",
                "Cooking Assistant": "#667eea"
            }.get(result["tool_used"], "#667eea")

            st.markdown(f"""
            <div class='assistant-message'>
                <div style='color: {tool_color}; font-size: 0.7rem; font-weight: 700;
                            text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.8rem;'>
                    🔧 {result['tool_used']}
                </div>
                {result['response'].replace(chr(10), '<br>')}
            </div>
            """, unsafe_allow_html=True)

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["response"],
                "tool_used": result["tool_used"]
            })

        except Exception as e:
            st.error(f"Error: {str(e)}")
