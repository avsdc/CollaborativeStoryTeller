## **Title: Collaborative StoryTeller**

## Description: 
The Collaborative StoryTeller Chatbot uses Python, Streamlit and Gemini model genai-3.5-flash.

The page is configured using streamlit, and a title is provided, using streamlit. A sidebar is also provided using streamlit.
The sidebar has a selectbox, that allows choosing a book genre from a selection of Action, Comedy, Drama, Sci-Fi and Mystery.
The list 'messages' is put into session_state, if it is not in session_state. Function display_messages(), displays existing messages.
Using st.chat_input, the user starts a story based on the selected genre, and user message is shown, using st.chat_markdown.
The user paragraph is appended to the messages list as a dictionary, with role as user, and content as user_para.
The history list prepares conversation history for the API.

A try except block is used to allow multi-turn conversation. In the try block, generate_content() returns a response from the model.
Parameters model, contents and config are passed to generate_content(). The model is genai-3.5-flash, the history list is passed to contents,
types.GenerateContentConfig passes system instruction, and a temperature value of 0.7 to config. Instructions are given by system_instruction
to allow for para by para construction of the story, with user and model writing alternate paragraphs, the temperature value of 0.7, 
allows creative story telling. The bot_para i.e. model's paragraph is wrapped using function bot_wrap, and then appended to list messages as a dictionary.

The except part of the try except block catches any errors, and a error message is displayed.
The st.rerun() statement at the end, halts the Streamlit script, and prompts the app to run from the very beginning. 
The purpose of the statement is to reflect changes made to the session state in the user interface.

When the story is completed, at the user interface, a download button is provided i.e. st.sidebar.download_button,
the story (content in list messages)is saved in the list story_text. This is saved in data, upon clicking of the download_button on the user interface, 
the story content gets saved in history.text, and is available for download.


## How to run:
At the anaconda prompt, change directory to user project directory, and type streamlit run app.py. The browser window opens up to 
url http:localhost:8501. User enters the paragraph in the text area at the bottom of page, and upon clicking of the arrow provided, 
the user para gets displayed. The user has to wait for the model to respond with model paragraph.So, the chat session is interactive 
and collaborative. User and model take turns writing paragraphs.

