import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import BaseMessage, HumanMessage

config={"configurable":{"thread_id":"1"}}

if 'message_history' not in st.session_state:
    st.session_state['message_history']=[]

#loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message["role"]):
        st.text(message["content"])



user_input=st.chat_input("type here ")


if user_input:

    # add user input to message_history
    st.session_state['message_history'].append({"role":"user","content":user_input})
    with st.chat_message("user"):
        st.text(user_input)

    # here we use chat model from backend 
    response=chatbot.invoke({"messages":[HumanMessage(content=user_input)]},config=config)
    ai_message=response["messages"][-1].content

    # add chat model  response in message_history
    st.session_state['message_history'].append({"role":"assistant","content":ai_message})
    with st.chat_message("assistant"):
        st.text(ai_message)