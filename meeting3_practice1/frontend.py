import streamlit as st
from backend import call_llm

# --- Page config ---
st.set_page_config(
    page_title="Language Learning Chatbot",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS ---
st.markdown("""
<style>
.main-header {
    text-align: center;
    color: #2E86AB;
    font-size: 2.5rem;
    margin-bottom: 1rem;
}
.user-info {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    padding: 1rem;
    border-radius: 10px;
    color: white;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

# --- Sidebar configuration ---
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    
    user_name = st.text_input("👤 Your Name", "DAVID")
    
    current_lang = st.selectbox(
        "🗣️ Current Language",
        ["English", "Spanish", "Hebrew", "French", "German", "Chinese", "Portuguese"],
        index=2
    )
    teach_lang = st.selectbox(
        "📚 Learn Language",
        ["English", "Spanish", "Hebrew", "French", "German", "Chinese", "Portuguese"],
        index=0
    )
    
    level = st.selectbox(
        "📊 Your Level",
        ["Beginner", "Intermediate", "Advanced"]
    )
    
    topic = st.selectbox(
        "🎯 Topic of Interest",
        ["General", "Travel", "Food", "Business", "Culture", "Technology", "Education"]
    )
    
    if st.button("🔄 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    


# --- Main area ---
st.markdown('<h1 class="main-header">🌍 Language Learning Chatbot</h1>', unsafe_allow_html=True)

if user_name:
    st.markdown(f"""
    <div class="user-info">
        <h3>👋 Hello {user_name}!</h3>
        <p>🎯 Learning: <strong>{teach_lang}</strong> | 🗣️ Speaking: <strong>{current_lang}</strong> | 📊 Level: <strong>{level}</strong></p>
        <p>💡 Focus Topic: <strong>{topic}</strong></p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.error("⚠️ Please enter your name in the sidebar to begin.")

# --- Chatbot logic ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Chat container ---
chat_container = st.container(height=400)

with chat_container:
    if not st.session_state.messages:
        st.info(f"💬 Start practicing {teach_lang} with me! Ask questions, practice conversations, or request exercises.")
    
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

# Input area with test button
col1, col2 = st.columns([4, 1])

with col1:
    prompt = st.text_input(f"💬 Practice {teach_lang} here...", key="user_input", label_visibility="collapsed", disabled=not user_name)

with col2:
    test_clicked = st.button("📝 Test", disabled=not user_name)

if user_name and (prompt or test_clicked):
    message = "test my vocabulary" if test_clicked else prompt
    
    if message:
        st.session_state.messages.append({"role": "user", "content": message})
        
        with st.spinner("🤔 Your teacher is thinking..."):
            response = call_llm(
                user_input=message,
                user_name=user_name,
                current_lang=current_lang,
                teach_lang=teach_lang,
                level=level,
                topic=topic,
                history=st.session_state.messages
            )
        
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
