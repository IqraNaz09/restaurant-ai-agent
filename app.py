
import streamlit as st
from agent import chat

st.set_page_config(
    page_title="Saffron Courtyard AI",
    page_icon="🍽️"
)

st.title("🍽️ Saffron Courtyard")
st.subheader("Your AI Restaurant Assistant")

st.write(
    "Ask me about our menu, place an order, "
    "book a table, or register a complaint."
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Customer input
if prompt := st.chat_input("Type your message here..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = chat(
                    prompt,
                    message_history=st.session_state.history
                )

                response = result.output

                st.session_state.history = result.all_messages()

            except Exception as error:
                response = f"Something went wrong: {error}"

            st.markdown(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
