import streamlit as st

st.set_page_config(page_title="HR Chatbot", page_icon="🤖")

st.title("🤖 HR Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

def get_response(msg):
    msg = msg.lower()

    if "leave" in msg:
        return "Employees get 12 casual leaves and 10 sick leaves."
    elif "salary" in msg:
        return "Salary is credited on the last working day of the month."
    else:
        return "Please contact HR for more details."

user_input = st.chat_input("Ask something...")

if user_input:
    reply = get_response(user_input)

    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("Bot", reply))

for sender, msg in st.session_state.messages:
    with st.chat_message("user" if sender == "You" else "assistant"):
        st.write(msg)