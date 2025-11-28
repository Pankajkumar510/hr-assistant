import streamlit as st
from agent.classifier import classify_intent
from agent.policy_agent import PolicyAgent
from agent.workflow_agent import WorkflowAgent

# Page configuration
st.set_page_config(
    page_title="HR Assistant",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    /* Main container styling */
    .main > div {
        padding-top: 2rem;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(90deg, #1e3a5f 0%, #2d5a87 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 2.2rem;
    }
    
    .main-header p {
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-size: 1rem;
    }
    
    /* Chat message styling */
    .chat-container {
        max-height: 400px;
        overflow-y: auto;
        padding: 1rem;
        background: #f8f9fa;
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 12px 18px;
        border-radius: 18px 18px 4px 18px;
        margin: 8px 0;
        max-width: 80%;
        margin-left: auto;
        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3);
    }
    
    .bot-message {
        background: white;
        color: #1e3a5f;
        padding: 12px 18px;
        border-radius: 18px 18px 18px 4px;
        margin: 8px 0;
        max-width: 80%;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    }
    
    .message-label {
        font-size: 0.75rem;
        opacity: 0.7;
        margin-bottom: 4px;
    }
    
    /* Sample questions cards */
    .sample-card {
        background: white;
        padding: 1.2rem;
        border-radius: 12px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        height: 100%;
    }
    
    .sample-card h4 {
        color: #1e3a5f;
        margin-bottom: 0.8rem;
        font-size: 1rem;
    }
    
    .sample-card ul {
        margin: 0;
        padding-left: 1.2rem;
    }
    
    .sample-card li {
        color: #555;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
    }
    
    /* Button styling */
    .stFormSubmitButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.6rem 2rem;
        border-radius: 25px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stFormSubmitButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: #f8f9fa;
    }
    
    /* Stats cards */
    .stat-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #e0e0e0;
    }
    
    .stat-number {
        font-size: 1.8rem;
        font-weight: bold;
        color: #667eea;
    }
    
    .stat-label {
        font-size: 0.85rem;
        color: #666;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def init_agents():
    return PolicyAgent("data/Corporate_IT_HR_Manual.pdf"), WorkflowAgent()

# Initialize agents
policy_agent, workflow_agent = init_agents()

if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.markdown("---")
    
    st.markdown("### 📊 Session Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{len([h for h in st.session_state.history if h[0] == 'user'])}</div>
            <div class="stat-label">Questions</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{len([h for h in st.session_state.history if h[0] == 'bot'])}</div>
            <div class="stat-label">Responses</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.history = []
        st.rerun()
    
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown("""
    This HR Assistant helps you with:
    - 📋 Company policies
    - 🗓️ Leave management
    - ❓ HR-related queries
    
    *Powered by Ollama & LangChain*
    """)

# Main header
st.markdown("""
<div class="main-header">
    <h1>🏢 HR Assistant</h1>
    <p>Your intelligent Corporate IT HR companion</p>
</div>
""", unsafe_allow_html=True)

# Main content area
col_main, col_samples = st.columns([2, 1])

with col_main:
    # Chat container
    st.markdown("### 💬 Conversation")
    
    if st.session_state.history:
        chat_html = '<div class="chat-container">'
        for sender, msg in st.session_state.history:
            if sender == "user":
                chat_html += f'''
                <div style="display: flex; justify-content: flex-end;">
                    <div class="user-message">
                        <div class="message-label">You</div>
                        {msg}
                    </div>
                </div>
                '''
            else:
                chat_html += f'''
                <div style="display: flex; justify-content: flex-start;">
                    <div class="bot-message">
                        <div class="message-label">🤖 HR Assistant</div>
                        {msg}
                    </div>
                </div>
                '''
        chat_html += '</div>'
        st.markdown(chat_html, unsafe_allow_html=True)
    else:
        st.info("👋 Hi! Ask me anything about HR policies, leave management, or company guidelines.")
    
    st.markdown("---")
    
    # Input form
    with st.form("user_input_form", clear_on_submit=True):
        user_input = st.text_input(
            "Type your question here...",
            "",
            placeholder="e.g., What is the leave policy?",
            label_visibility="collapsed"
        )
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 4])
        with col_btn1:
            submitted = st.form_submit_button("🚀 Send", use_container_width=True)

with col_samples:
    st.markdown("### 💡 Quick Questions")
    
    st.markdown("""
    <div class="sample-card">
        <h4>📋 Policy Questions</h4>
        <ul>
            <li>What is the leave policy?</li>
            <li>What are the working hours?</li>
            <li>What is the dress code?</li>
            <li>What is the overtime policy?</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class="sample-card">
        <h4>🗓️ Leave Management</h4>
        <ul>
            <li>What is my leave balance?</li>
            <li>Apply leave from 2025-12-01 to 2025-12-03</li>
            <li>Apply sick leave for tomorrow</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Process the question
if submitted and user_input:
    st.session_state.history.append(("user", user_input))
    intent = classify_intent(user_input)

    with st.spinner("🤔 Thinking... please wait"):
        if intent in ["leave_request", "leave_balance"]:
            reply = workflow_agent.handle_request(user_input)
            st.session_state.history.append(("bot", str(reply)))
        else:
            answer, _ = policy_agent.answer_question(user_input)
            st.session_state.history.append(("bot", answer))
    
    st.rerun()

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #888; font-size: 0.85rem;'>🏢 Corporate IT HR Assistant • Built with Streamlit & Ollama</p>",
    unsafe_allow_html=True
)
