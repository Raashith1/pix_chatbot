import os, json
from groq import Groq
from faq import ingest_faq, get_relevant_qa, faq_path
from sql import generate_sql_query, run_query

client = Groq()
ingest_faq(faq_path)

def search_faq(question):
    return get_relevant_qa(question)["metadatas"][0]

def query_products(question):
    reply = generate_sql_query(question)
    sql = reply.split("<SQL>")[1].split("</SQL>")[0].strip()
    df = run_query(sql)
    return [] if df is None else df.head(10).to_dict(orient="records")

FUNCS = {"search_faq": search_faq, "query_products": query_products}

tools = [{"type": "function", "function": {
    "name": name, "description": desc,
    "parameters": {"type": "object",
        "properties": {"question": {"type": "string"}},
        "required": ["question"]}}}
    for name, desc in [
        ("search_faq", "Search Printerpix FAQs: policies, delivery, gift advice"),
        ("query_products", "Get product prices, bestsellers, ratings, discounts")]]

def agent(query):
    messages = [
        {"role": "system", "content": "You are Printerpix's assistant. Answer only from tool results. "
         "If a requested product isn't found, say it is a customised gift: add photographs "
         "and we will specify the price. Otherwise, if unsure, say you don't know."},
        {"role": "user", "content": query}]
    for _ in range(5):
        msg = client.chat.completions.create(
            model=os.environ["GROQ_MODEL"], messages=messages, tools=tools
        ).choices[0].message
        messages.append(msg)
        if not msg.tool_calls:
            return msg.content
        for call in msg.tool_calls:
            try:
                args = json.loads(call.function.arguments)
                result = FUNCS[call.function.name](**args)
            except Exception as e:
                result = f"Tool error: {e}"
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": json.dumps(result, default=str)})
    return "Sorry, I couldn't complete that."