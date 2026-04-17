# step 1: initialize sarvam AI client using your API key

import streamlit as st
from sarvamai import SarvamAI
import re  

# step 2: set title of the web app

client = SarvamAI(api_subscription_key="sk_8q1a1ool_PJNs24kRkbN5FML47sJSl8k7")


#favicon set

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",  
    layout="wide"
)

# Header css
st.markdown("""
<style>

/*Deploy button hide */
button[kind="header"] {
    display: none !important;
}

/* Header ka sirf right part hide (Deploy area) */
div[data-testid="stToolbar"] {
    right: 2rem;
}

/* Footer hide (optional) */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# title 
st.title("Sarvam AI chatbot 🚀")





# step 3: Create memory to store chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "Only give final answer. Do not include thinking or <think> tags."
        }
    ]

# step 4: Display previous messages
for message in st.session_state.messages:
    if message["role"] != "system":   
        with st.chat_message(message['role']):
            st.write(message['content'])

# step 5: create input box
user_input = st.chat_input("type your message here...")

# step 6: when user sends message
if user_input:

    # display user message
    st.chat_message("user").write(user_input)

    # Store user message in memory
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Step 7: Send message to Sarvam AI
    try:
        response = client.chat.completions(
            model="sarvam-m",
            messages=st.session_state.messages
        )

        ai_reply = response.choices[0].message.content

        #REMOVE <think> PART
        ai_reply = re.sub(r"<think>.*?</think>", "", ai_reply, flags=re.DOTALL).strip()

    except Exception as e:
        ai_reply = f"Error: {str(e)}"

    # step 9: Display AI reply
    st.chat_message("assistant").write(ai_reply)

    # step 10: store AI reply in memory
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_reply
    })