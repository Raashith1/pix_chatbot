import streamlit as st
from faq import ingest_faq,faq_chain
from router import  routerLayer
from pathlib import Path
from sql import sql_chain
faqs_path = Path(__file__).parent / "resources/printerpix_faqs.csv"
ingest_faq(faqs_path)
def ask(query):
    route = routerLayer(query).name
    if route == "faq":
        return faq_chain(query)
    elif route == "sql":
        return sql_chain(query)
    else:
        return f"router {route} id not imlemented"
st.title("Pix chatbot")

query = st.chat_input("Write your query?")




if "messages" not in st.session_state:
    st.session_state["messages"] = []

for messages in st.session_state["messages"]:
    with st.chat_message(messages['role']):
        st.markdown(messages['content'])
if query:
    with st.chat_message('user'):
        st.markdown(query)
    st.session_state["messages"].append({'role':'user','content':query})

    response = ask(query)
    with st.chat_message('assistant'):
        st.markdown(response)
    st.session_state["messages"].append({'role': 'assistant', 'content': response})
