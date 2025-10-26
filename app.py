import streamlit as st
from query_engine import QueryEngine

# Page configuration
st.set_page_config(
    page_title="Hybrid RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "query_engine" not in st.session_state:
    st.session_state.query_engine = QueryEngine()

# Sidebar for settings
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Hybrid mode toggle
    hybrid_mode = st.toggle(
        "Hybrid Mode",
        value=True,
        help="Enable to use both Vector + Graph search. Disable for Vector-only search."
    )
    
    st.divider()
    
    # Mode explanation
    if hybrid_mode:
        st.success("🔗 **Hybrid Mode Active**")
        st.caption("Using Vector Search + Knowledge Graph")
    else:
        st.info("📊 **Vector-Only Mode**")
        st.caption("Using Vector Search only")
    
    st.divider()
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    
    # Information
    st.markdown("### 💡 About")
    st.caption("""
    This chatbot demonstrates the difference between:
    - **Vector-Only RAG**: Uses semantic search to find relevant documents
    - **Hybrid RAG**: Combines vector search with knowledge graph relationships for multi-hop reasoning
    """)

# Main chat interface
st.title("🤖 Hybrid RAG Chatbot")
st.caption("Ask questions about medical relationships and drug interactions")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # Display mode badge for assistant messages
        if message["role"] == "assistant" and "mode" in message:
            mode_badge = "🔗 Hybrid" if message["mode"] else "📊 Vector-Only"
            st.caption(f"*Answered using: {mode_badge}*")

# Chat input
if prompt := st.chat_input("Ask a question..."):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Get answer using the selected mode
                answer = st.session_state.query_engine.answer(prompt, hybrid=hybrid_mode)
                
                # Display answer
                st.markdown(answer)
                
                # Display mode badge
                mode_badge = "🔗 Hybrid" if hybrid_mode else "📊 Vector-Only"
                st.caption(f"*Answered using: {mode_badge}*")
                
                # Add assistant message to chat
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "mode": hybrid_mode
                })
            
            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg,
                    "mode": hybrid_mode
                })

# Example questions in an expander
with st.expander("📝 Example Questions"):
    st.markdown("""
    Try asking questions like:
    - What is the connection between Zylopram and renal failure?
    - Is there any relationship between lisinopril and the APOE gene?
    - How does metformin interact with lisinopril?
    - What are the risks of combining metformin and lisinopril in kidney disease patients?
    
    **Tip:** Try the same question with Hybrid Mode ON and OFF to see the difference!
    """)