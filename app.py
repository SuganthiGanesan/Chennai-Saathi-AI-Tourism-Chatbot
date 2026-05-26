# app.py
import streamlit as st
import json
from src.chatbot_v2 import StrictChennaiSaathi
import time

def show_typing_effect(text, delay=0.02):
    """Show text with typing effect"""
    placeholder = st.empty()
    displayed = ""
    for char in text:
        displayed += char
        placeholder.markdown(displayed + "▌")
        time.sleep(delay)
    placeholder.markdown(text)

# Page config
st.set_page_config(
    page_title="Chennai Saathi",
    page_icon="🚇",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern CSS
# Simple Light CSS
st.markdown("""
<style>
    /* Clean light background */
    .main {
        background: #f5f7fa;
    }
    
    .stApp {
        background: #f5f7fa;
    }
    
    /* Header */
    .header-container {
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, #4CAF50 0%, #2196F3 100%);
        border-radius: 15px;
        margin-bottom: 2rem;
    }
    
    .main-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: white;
        margin: 0;
    }
    
    .sub-title {
        font-size: 1.1rem;
        color: white;
        margin-top: 0.5rem;
    }
    
    /* Chat messages */
    .stChatMessage {
        background: white !important;
        border: 1px solid #e0e0e0 !important;
        border-radius: 10px !important;
        padding: 1rem !important;
        margin: 0.5rem 0 !important;
    }
    
    /* Fact cards */
    .fact-card {
        background: #f9f9f9;
        border-left: 3px solid #2196F3;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
    
    .fact-header {
        font-size: 1rem;
        font-weight: 600;
        color: #2196F3;
        margin-bottom: 0.5rem;
    }
    
    .fact-content {
        font-size: 0.9rem;
        color: #333;
        line-height: 1.6;
    }
    
    .fact-detail {
        margin: 0.2rem 0;
        color: #555;
    }
    
    /* Buttons */
    .stButton button {
        background: white !important;
        color: #333 !important;
        border: 1px solid #ddd !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
        transition: all 0.2s !important;
    }
    
    .stButton button:hover {
        background: #f0f0f0 !important;
        border-color: #2196F3 !important;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: white !important;
        border-right: 1px solid #e0e0e0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="header-container">
    <div class="main-title">🚇 Chennai Saathi</div>
    <div class="sub-title">சென்னை சாத்தி • Your AI-Powered Chennai Guide</div>
</div>
""", unsafe_allow_html=True)

# Load chatbot
@st.cache_resource
def load_chatbot():
    return StrictChennaiSaathi()

try:
    bot = load_chatbot()
    st.success("✅ System Ready! Ask me anything about Chennai Metro, restaurants, or attractions!")
except FileNotFoundError:
    st.error("❌ Knowledge base not found!")
    st.info("💡 Run this first: `python src/create_kb.py`")
    st.stop()
except Exception as e:
    st.error(f"❌ Error loading system: {e}")
    st.stop()

# Sidebar
with st.sidebar:
    st.markdown("### 🎯 About")
    st.markdown("Your AI guide for Chennai! Ask about metro routes, restaurants, tourist spots, and more.")
    
    st.divider()
    
    # Stats with modern metrics
    st.markdown("### 📊 Database")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("🚇 Stations", "8")
        st.metric("🍽️ Restaurants", "6")
    with col2:
        st.metric("🏛️ Attractions", "6")
        st.metric("💯 Free", "Yes!")
    
    st.divider()
    
    st.markdown("### 💡 Quick Questions")
    
    examples = [
        ("🍳", "Best breakfast spots"),
        ("🍛", "Chettinad restaurants"),
        ("🏖️", "Marina Beach info"),
        ("🛕", "Temple timings"),
        ("🅿️", "Stations with parking"),
        ("💰", "Budget restaurants"),
        ("🚇", "Metro routes"),
        ("🌆", "Tourist attractions")
    ]
    
    for emoji, text in examples:
        if st.button(f"{emoji} {text}", key=text, use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": text})
            with st.spinner("🔍 Searching database..."):
                result = bot.ask(text)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result['answer'],
                    "facts": result['facts']
                })
            st.rerun()
    
    st.divider()
    
    st.markdown("### 🛠️ Tech Stack")
    st.markdown("• **LLM**: Ollama (Llama 3.2)")
    st.markdown("• **Vector DB**: FAISS")
    st.markdown("• **Embeddings**: Sentence Transformers")
    st.markdown("• **Framework**: LangChain")
    st.markdown("• **UI**: Streamlit")
    st.markdown("• **Cost**: 100% Free! 🎉")
    
    st.divider()
    
    st.markdown("### 👩‍💻 Developer")
    st.markdown("**Kanmani (Suganthi Ganesan)**")
    st.markdown("*M.Sc IT - AI/ML Specialization*")
    st.markdown("📍 Chennai, Tamil Nadu")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "வணக்கம்! 🙏 Hi! I'm Chennai Saathi, your AI-powered local guide.\n\nI can help you with:\n• 🚇 Chennai Metro routes and timings\n• 🍽️ Restaurant recommendations\n• 🏛️ Tourist attractions and places to visit\n\nWhat would you like to know?",
            "facts": []
        }
    ]

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # Display facts if available
        if message["role"] == "assistant" and "facts" in message and len(message["facts"]) > 0:
            with st.expander(f"📊 {len(message['facts'])} Source(s) Used - Click to View Details"):
                for i, fact in enumerate(message['facts'], 1):
                    if fact['type'] == 'Restaurant':
                        st.markdown(f"""
                        <div class="fact-card">
                            <div class="fact-header">🍽️ {fact['name']}</div>
                            <div class="fact-content">
                                <div class="fact-detail"><strong>Cuisine:</strong> {fact['cuisine']}</div>
                                <div class="fact-detail"><strong>Location:</strong> {fact['location']}</div>
                                <div class="fact-detail"><strong>Specialties:</strong> {', '.join(fact['specialties'][:3])}</div>
                                <div class="fact-detail"><strong>Price Range:</strong> {fact['price_range']}</div>
                                <div class="fact-detail"><strong>Rating:</strong> ⭐ {fact['rating']}/5</div>
                                <div class="fact-detail"><strong>Timings:</strong> {fact['timings']}</div>
                                <div class="fact-detail"><strong>Vegetarian:</strong> {fact['vegetarian']}</div>
                                <div class="fact-detail"><strong>Nearest Metro:</strong> {fact['metro']}</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    elif fact['type'] == 'Tourist Attraction':
                        st.markdown(f"""
                        <div class="fact-card">
                            <div class="fact-header">🏛️ {fact['name']}</div>
                            <div class="fact-content">
                                <div class="fact-detail"><strong>Type:</strong> {fact['attraction_type']}</div>
                                <div class="fact-detail"><strong>Location:</strong> {fact['location']}</div>
                                <div class="fact-detail"><strong>Timings:</strong> {fact['timings']}</div>
                                <div class="fact-detail"><strong>Entry Fee:</strong> {fact['entry_fee']}</div>
                                <div class="fact-detail"><strong>Best Time:</strong> {fact['best_time']}</div>
                                <div class="fact-detail"><strong>Duration:</strong> {fact['duration']}</div>
                                <div class="fact-detail"><strong>Nearest Metro:</strong> {fact['metro']}</div>
                                <div class="fact-detail"><strong>Highlights:</strong> {', '.join(fact['highlights'][:3])}</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    elif fact['type'] == 'Metro Station':
                        st.markdown(f"""
                        <div class="fact-card">
                            <div class="fact-header">🚇 {fact['name']}</div>
                            <div class="fact-content">
                                <div class="fact-detail"><strong>Line:</strong> {fact['line']}</div>
                                <div class="fact-detail"><strong>Timings:</strong> {fact['timings']}</div>
                                <div class="fact-detail"><strong>Facilities:</strong> {', '.join(fact['facilities'])}</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

# Chat input
if prompt := st.chat_input("Ask about Chennai...", key="chat_input"):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get bot response
    with st.chat_message("assistant"):
        # Show what's happening
        status = st.status("Processing your question...", expanded=True)
        
        with status:
            st.write("🔍 Searching database...")
            time.sleep(0.5)
            
            try:
                # Search phase
                st.write("📚 Finding relevant information...")
                result = bot.ask(prompt)
                
                st.write(f"✅ Found {len(result['facts'])} sources!")
                time.sleep(0.3)
                
                status.update(label="✅ Complete!", state="complete", expanded=False)
                
                # Show answer
                st.markdown(result['answer'])
                
                # Show facts
                if len(result['facts']) > 0:
                    with st.expander(f"📊 {len(result['facts'])} Sources Used"):
                        for fact in result['facts']:
                            if fact['type'] == 'Restaurant':
                                st.markdown(f"""
                                <div class="fact-card">
                                    <div class="fact-header">🍽️ {fact['name']}</div>
                                    <div class="fact-content">
                                        <div class="fact-detail">📍 {fact['location']}</div>
                                        <div class="fact-detail">🍴 {fact['cuisine']}</div>
                                        <div class="fact-detail">💰 {fact['price_range']}</div>
                                        <div class="fact-detail">⭐ {fact['rating']}/5</div>
                                    </div>
                                </div>
                                """, unsafe_allow_html=True)
                            
                            elif fact['type'] == 'Tourist Attraction':
                                st.markdown(f"""
                                <div class="fact-card">
                                    <div class="fact-header">🏛️ {fact['name']}</div>
                                    <div class="fact-content">
                                        <div class="fact-detail">🎫 {fact['entry_fee']}</div>
                                        <div class="fact-detail">🕐 {fact['timings']}</div>
                                        <div class="fact-detail">⏱️ {fact['duration']}</div>
                                    </div>
                                </div>
                                """, unsafe_allow_html=True)
                            
                            elif fact['type'] == 'Metro Station':
                                st.markdown(f"""
                                <div class="fact-card">
                                    <div class="fact-header">🚇 {fact['name']}</div>
                                    <div class="fact-content">
                                        <div class="fact-detail">🚉 {fact['line']}</div>
                                        <div class="fact-detail">🕐 {fact['timings']}</div>
                                    </div>
                                </div>
                                """, unsafe_allow_html=True)
                
                # Add to session
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result['answer'],
                    "facts": result['facts']
                })
                
            except Exception as e:
                status.update(label="❌ Error", state="error")
                st.error(f"Error: {e}")

# Footer
st.divider()
col1, col2, col3 = st.columns(3)
with col1:
    st.caption("⚡ Powered by AI")
with col2:
    st.caption("💯 100% Free")
with col3:
    st.caption("🔒 Privacy-First")