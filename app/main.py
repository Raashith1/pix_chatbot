import streamlit as st
from faq import ingest_faq,faq_chain
from router import  routerLayer
from pathlib import Path
from sql import sql_chain
from translate import to_english, translate
from agent import agent
faqs_path = Path(__file__).parent / "resources/printerpix_faqs.csv"
ingest_faq(faqs_path)
@st.cache_data(ttl=3600, show_spinner="Thinking...")
def cached_ask(query):
    return ask(query)
def ask(query):
    language, english = to_english(query)
    print("Language:", language, "| English:", english)

    if routerLayer(english).name == "faq":
        answer = faq_chain(english)
    else:
        answer = sql_chain(english)

    if language != "English":
        answer = translate(answer, language)
    return answer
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

    language, english = to_english(query)
    print("Language:", language, "| English:", english)

    response = agent(english)
    if language != "English":
        response = translate(response, language)
    with st.chat_message('assistant'):
        st.markdown(response)
    st.session_state["messages"].append({'role': 'assistant', 'content': response})