# app.py
import streamlit as st
import os
from google import genai
from google.genai import types
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

story_text=[]

# attempts to load api key from .env
try:
    API_KEY = os.getenv("GEMINI_API_KEY")
except Exception as e:
    st.error("Couldn't initialize the key.") 
    st.stop() 
    
# Initialize the GenAI Client
client = genai.Client(api_key=API_KEY)  

# 2. Set up the Gemini Model (using the flash model as the default)
MODEL_ID = "gemini-3.5-flash"

SYSTEM_INSTRUCTION = """
       You are a collaborative storyteller chatbot.
       You and the user will take turns writing the story.
       When the user provides a prompt, start a story, but do not finish it.
       Write only 1 or 2 paragraphs per turn, then stop so the user can continue.
       Leave the plot open for the user to add the next plot twist or action.
       """

# Configure Streamlit page
st.set_page_config(page_title="Story Teller Chatbot", layout="centered")

# Sidebar configuration
with st.sidebar:
        
    # Genre selection dropdown
    st.header("Book Genres")
    genres = ["Action", "Comedy", "Drama", "Sci-Fi", "Mystery"]
    selected_genre = st.selectbox("Choose a Movie Genre:", genres)
    st.write(f"Currently chatting about: **{selected_genre}**")

st.title(f":open_book: {selected_genre} - StoryTeller Chatbot")

# --- Put messages in session state ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Saving the Content ---
# 5. Save/Export feature
st.sidebar.divider()
st.sidebar.subheader("💾 Save Your Story")

story_text="\n".join([f"{msg['content']}" for msg in st.session_state.messages])   
st.sidebar.download_button(
    label="Download as TXT",
    data=story_text,
    file_name="history.txt",
    mime="text/plain"
)

st.sidebar.divider()
# Find the absolute path to the current script's directory
current_dir = Path(__file__).parent if "__file__" in locals() else Path.cwd()
image_path = current_dir / "assets" / "mystery.jpg"

# Display it in the sidebar safely
st.sidebar.image(str(image_path))              

  
def display_messages():
    global story_text       
    #Display all messages in the chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            story_text+="\n".join(msg['content']) 
            
 
# Display existing messages
display_messages()

# wrap the response from the assistant
def bot_wrap(raw_text):
    """Add a friendly tone to AI responses"""
    return (
        "Interesting! :open_book:\n\n"
        f"{raw_text.strip()}\n\n"
        
    )

#user and assistant paragraphs
if user_para:=st.chat_input("Start a story, write the next paragraph."):
    
    # Show user message
    with st.chat_message("USER"):
        st.markdown(user_para)
    st.session_state.messages.append({"role": "USER", "content": user_para})
    
    # Prepare conversation history for the API
    history = [
        types.Content(
            role=msg["role"], 
            parts=[types.Part.from_text(text=msg["content"])]
        )
        for msg in st.session_state.messages
    ]


    # Show thinking indicator while processing
    with st.chat_message("MODEL"):
      with st.spinner("🤔 Thinking..."):

           try:
                # Allows multi-turn conversational history
                response = client.models.generate_content(
                    model=MODEL_ID,
                    contents=history,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTION,
                        temperature=0.7, # Allows for creative storytelling
                    )
                )
                answer = response.text
                bot_para=bot_wrap(answer)
                st.markdown(bot_para)
                
            # Record the bot's response
                st.session_state.messages.append({"role": "MODEL", "content": bot_para})
                
           except Exception as e:
                st.error(f"An error occurred while generating the story: {e}")
    
         
st.rerun() 