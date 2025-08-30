import streamlit as st
import re
import random

# Page configuration
st.set_page_config(
    page_title="Text to Emoji Converter",
    page_icon="😎",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Dictionary mapping common words/concepts to emojis
emoji_mapping = {
    # Emotions
    "happy": ["😊", "😄", "😁", "🙂", "😀"],
    "sad": ["😢", "😭", "😔", "😞", "☹️"],
    "angry": ["😠", "😡", "🤬", "😤", "💢"],
    "love": ["❤️", "💕", "😍", "🥰", "💘"],
    "laugh": ["😂", "🤣", "😆", "😹", "🤭"],
    
    # Objects
    "food": ["🍔", "🍕", "🍗", "🍰", "🍎"],
    "drink": ["🍺", "🍷", "🥤", "☕", "🧃"],
    "car": ["🚗", "🚙", "🏎️", "🚓", "🚘"],
    "book": ["📚", "📖", "📕", "📙", "📘"],
    "music": ["🎵", "🎶", "🎸", "🎹", "🎷"],
    
    # Nature
    "sun": ["☀️", "🌞", "🌅", "🌄", "🌻"],
    "moon": ["🌙", "🌛", "🌜", "🌝", "🌚"],
    "tree": ["🌲", "🌳", "🌴", "🎄", "🌵"],
    "flower": ["🌸", "🌹", "🌺", "🌻", "🌼"],
    "animal": ["🐶", "🐱", "🐼", "🦁", "🐘"],
    
    # Common words
    "yes": ["👍", "✅", "✓", "🆗", "👌"],
    "no": ["👎", "❌", "❎", "🚫", "🙅"],
    "hello": ["👋", "🖐️", "🤚", "🙋", "🤗"],
    "bye": ["👋", "✌️", "💨", "🚶", "🏃"],
    "thanks": ["🙏", "💯", "👏", "🤝", "💐"],
    
    # Technology
    "computer": ["💻", "🖥️", "⌨️", "🖱️", "🖨️"],
    "phone": ["📱", "☎️", "📞", "📲", "🤳"],
    "game": ["🎮", "🎯", "🎲", "🎰", "🎪"],
    "camera": ["📷", "📸", "🎥", "📹", "📽️"],
    "time": ["⏰", "⌚", "⏱️", "🕰️", "📅"],
}

def text_to_emoji(text):
    """Convert text to emojis based on word matching"""
    if not text:
        return ""
    
    # Convert to lowercase for matching
    text = text.lower()
    
    # Split into words
    words = re.findall(r'\b\w+\b', text)
    
    # Convert each word to emoji if possible
    emoji_text = ""
    for word in words:
        if word in emoji_mapping:
            # Randomly select an emoji from the options
            emoji = random.choice(emoji_mapping[word])
            emoji_text += emoji + " "
        else:
            # For words not in our mapping, try to find partial matches
            found_match = False
            for key in emoji_mapping:
                if key in word or word in key:
                    emoji = random.choice(emoji_mapping[key])
                    emoji_text += emoji + " "
                    found_match = True
                    break
            
            # If no match found, use a random emoji
            if not found_match:
                # Use the first letter to determine a random emoji
                random_emojis = ["❓", "⭐", "🔄", "🔹", "✨", "🌈", "🎯", "🎨", "🎭", "🧩"]
                emoji_text += random.choice(random_emojis) + " "
    
    return emoji_text

# Main UI
st.markdown("<h1 style='text-align: center; color: #00d4ff;'>✨ Text to Emoji Converter ✨</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.2rem;'>Enter your text below and watch it transform into emojis!</p>", unsafe_allow_html=True)

# Input text area
user_input = st.text_area("Enter your text here:", height=150, 
                          placeholder="Example: I am happy to see you! Let's get some food and listen to music.")

# Convert button
if st.button("Convert to Emoji", use_container_width=True, type="primary"):
    if user_input:
        emoji_result = text_to_emoji(user_input)
        
        # Display the result
        st.markdown("### Your Emoji Translation:")
        st.markdown(f"<div style='background-color: rgba(255, 255, 255, 0.1); padding: 20px; border-radius: 10px; font-size: 2rem; text-align: center;'>{emoji_result}</div>", unsafe_allow_html=True)
        
        # Copy button
        st.markdown("<div style='text-align: center; margin-top: 10px;'>Click to copy your emoji message!</div>", unsafe_allow_html=True)
        st.code(emoji_result, language=None)
    else:
        st.warning("Please enter some text to convert!")

# Examples section
with st.expander("See some examples"):
    examples = {
        "I am happy to see you!": text_to_emoji("I am happy to see you!"),
        "Let's get some food and listen to music": text_to_emoji("Let's get some food and listen to music"),
        "I love reading books about animals": text_to_emoji("I love reading books about animals"),
        "Good morning! Have a nice day": text_to_emoji("Good morning! Have a nice day")
    }
    
    for example_text, example_emoji in examples.items():
        st.markdown(f"**Original:** {example_text}")
        st.markdown(f"**Emoji:** {example_emoji}")
        st.divider()

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center;'>Made with ❤️ by Emoji Converter</p>", unsafe_allow_html=True)

# Custom CSS for better styling
st.markdown("""
<style>
    /* Modern styling */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        color: #ffffff;
    }
    
    .stTextArea textarea {
        background-color: rgba(255, 255, 255, 0.1);
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .stButton button {
        background: linear-gradient(90deg, #00d4ff 0%, #0099cc 100%);
        color: white;
        font-weight: bold;
        border: none;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 15px rgba(0, 212, 255, 0.5);
    }
    
    .stExpander {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    div[data-testid="stCodeBlock"] {
        background-color: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        cursor: pointer;
    }
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        color: #ffffff;
    }
    
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #00d4ff 0%, #0099cc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-shadow: 0 0 20px rgba(0, 212, 255, 0.3);
    }
    
    .chat-message {
        padding: 1rem;
        border-radius: 1rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: flex-start;
        gap: 1rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .user-message {
        background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%);
        color: white;
        margin-left: 2rem;
        box-shadow: 0 4px 15px rgba(0, 212, 255, 0.3);
    }
    
    .assistant-message {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        margin-right: 2rem;
        color: #ffffff;
        backdrop-filter: blur(10px);
    }
    
    .message-avatar {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        font-weight: bold;
    }
    
    .user-avatar {
        background: linear-gradient(135deg, #ff6b6b, #ee5a24);
        color: white;
        box-shadow: 0 2px 10px rgba(255, 107, 107, 0.4);
    }
    
    .assistant-avatar {
        background: linear-gradient(135deg, #4ecdc4, #44a08d);
        color: white;
        box-shadow: 0 2px 10px rgba(78, 205, 196, 0.4);
    }
    
    .sidebar-content {
        padding: 1rem;
    }
    
    .model-info {
        background: rgba(255, 255, 255, 0.1);
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
        color: #ffffff;
    }
    
    .stButton > button {
        width: 100%;
        border-radius: 0.5rem;
        background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%);
        border: none;
        color: white;
        font-weight: bold;
        padding: 0.75rem 1.5rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 212, 255, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 212, 255, 0.5);
        background: linear-gradient(135deg, #0099cc 0%, #00d4ff 100%);
    }
    
    .stTextInput > div > div > input {
        border-radius: 0.5rem;
        border: 2px solid rgba(255, 255, 255, 0.2);
        padding: 0.75rem 1rem;
        background: rgba(255, 255, 255, 0.1);
        color: #ffffff;
        backdrop-filter: blur(10px);
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #00d4ff;
        box-shadow: 0 0 0 0.2rem rgba(0, 212, 255, 0.25);
        background: rgba(255, 255, 255, 0.15);
    }
    
    .stTextInput > div > div > input::placeholder {
        color: rgba(255, 255, 255, 0.6);
    }
    
    .typing-indicator {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 1rem;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 1rem;
        margin-right: 2rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .typing-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #00d4ff;
        animation: typing 1.4s infinite ease-in-out;
        box-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
    }
    
    .typing-dot:nth-child(1) { animation-delay: -0.32s; }
    .typing-dot:nth-child(2) { animation-delay: -0.16s; }
    
    @keyframes typing {
        0%, 80%, 100% { transform: scale(0); }
        40% { transform: scale(1); }
    }
    
    /* Additional dark theme elements */
    .stMarkdown {
        color: #ffffff;
    }
    
    .stSidebar {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .stSidebar .stMarkdown {
        color: #ffffff;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #0099cc 0%, #00d4ff 100%);
    }
</style>
""", unsafe_allow_html=True)

class OllamaClient:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.model = "gemma3:1b"
    
    def generate_response(self, prompt: str, stream: bool = True) -> str:
        """Generate response from Ollama API"""
        try:
            url = f"{self.base_url}/api/generate"
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": stream,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "top_k": 40,
                    "num_predict": 1000
                }
            }
            
            if stream:
                return self._stream_response(url, payload)
            else:
                response = requests.post(url, json=payload, timeout=30)
                response.raise_for_status()
                return response.json()["response"]
                
        except requests.exceptions.RequestException as e:
            st.error(f"Error connecting to Ollama: {str(e)}")
            return "I'm sorry, I'm having trouble connecting to the AI model. Please make sure Ollama is running and the Gemma3:1b model is available."
        except Exception as e:
            st.error(f"Unexpected error: {str(e)}")
            return "An unexpected error occurred. Please try again."
    
    def _stream_response(self, url: str, payload: Dict[str, Any]) -> str:
        """Handle streaming response from Ollama"""
        try:
            response = requests.post(url, json=payload, stream=True, timeout=30)
            response.raise_for_status()
            
            full_response = ""
            for line in response.iter_lines():
                if line:
                    try:
                        data = json.loads(line.decode('utf-8'))
                        if 'response' in data:
                            full_response += data['response']
                        if data.get('done', False):
                            break
                    except json.JSONDecodeError:
                        continue
            
            return full_response
            
        except Exception as e:
            st.error(f"Error in streaming response: {str(e)}")
            return "Error occurred while generating response."

def initialize_session_state():
    """Initialize session state variables"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'ollama_client' not in st.session_state:
        st.session_state.ollama_client = OllamaClient()

def display_chat_message(role: str, content: str):
    """Display a chat message with proper styling"""
    if role == "user":
        st.markdown(f"""
        <div class="chat-message user-message">
            <div class="message-avatar user-avatar">👤</div>
            <div style="flex: 1;">
                <strong>You:</strong><br>
                {content}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-message assistant-message">
            <div class="message-avatar assistant-avatar">🤖</div>
            <div style="flex: 1;">
                <strong>Gemma AI:</strong><br>
                {content}
            </div>
        </div>
        """, unsafe_allow_html=True)

def main():
    # Initialize session state
    initialize_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🤖 Gemma AI Chat</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Settings")
        
        # Model information
        st.markdown("""
        <div class="model-info">
            <strong>Model:</strong> Gemma3:1b<br>
            <strong>Provider:</strong> Ollama<br>
            <strong>Status:</strong> Active
        </div>
        """, unsafe_allow_html=True)
        
        # Clear chat button
        if st.button("🗑️ Clear Chat", key="clear_chat"):
            st.session_state.messages = []
            st.rerun()
        
        # About section
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("""
        This chat interface uses the **Gemma3:1b** model powered by Ollama.
        
        **Features:**
        - Real-time chat with AI
        - Streaming responses
        - Modern UI design
        - Conversation history
        
        **Requirements:**
        - Ollama running locally
        - Gemma3:1b model installed
        """)
        
        # Installation instructions
        st.markdown("### 📥 Installation")
        st.markdown("""
        ```bash
        # Install Ollama
        curl -fsSL https://ollama.ai/install.sh | sh
        
        # Pull the model
        ollama pull gemma3:1b
        
        # Run this app
        streamlit run app.py
        ```
        """)
    
    # Main chat area
    col1, col2, col3 = st.columns([1, 8, 1])
    
    with col2:
        # Display chat messages
        for message in st.session_state.messages:
            display_chat_message(message["role"], message["content"])
        
        # Chat input
        st.markdown("---")
        
        # Input form
        with st.form(key="chat_form", clear_on_submit=True):
            user_input = st.text_area(
                "💬 Type your message here...",
                height=100,
                placeholder="Ask me anything! I'm powered by gemma3:1b...",
                key="user_input"
            )
            
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                submit_button = st.form_submit_button("🚀 Send Message")
        
        # Handle form submission
        if submit_button and user_input.strip():
            # Add user message to chat
            st.session_state.messages.append({"role": "user", "content": user_input.strip()})
            
            # Display user message
            display_chat_message("user", user_input.strip())
            
            # Show typing indicator
            with st.spinner("🤖 Gemma is thinking..."):
                # Get AI response
                ai_response = st.session_state.ollama_client.generate_response(user_input.strip())
                
                # Add AI response to chat
                st.session_state.messages.append({"role": "assistant", "content": ai_response})
                
                # Display AI response
                display_chat_message("assistant", ai_response)
            
            # Rerun to update the display
            st.rerun()

if __name__ == "__main__":
    main()
