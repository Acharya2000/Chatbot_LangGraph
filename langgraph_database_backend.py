from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph.message import add_messages
import os
from dotenv import load_dotenv
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3


#create a database 
conn=sqlite3.connect(database="chatbot_db",check_same_thread=False)
#create the checkpointer
checkpointer= SqliteSaver(conn=conn)


#create the state
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
model=ChatOpenAI(api_key=api_key,model="gpt-4o-mini")


def chat_node(state: ChatState):

    # take user query from state
    messages = state['messages']

    # send to llm
    response = model.invoke(messages)

    # response store state
    return {'messages': [response]}

graph = StateGraph(ChatState)

# add nodes
graph.add_node('chat_node', chat_node)

graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

chatbot = graph.compile(checkpointer=checkpointer)

# #test
# CONFIG={'configurable': {'thread_id':"thread-1"}}
# initial_state={"messages":[HumanMessage(content="what is my name")]}

# respnse=chatbot.invoke(initial_state,config=CONFIG)
# print(respnse)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(checkpoint.config['configurable']['thread_id'])

    return list(all_threads)



