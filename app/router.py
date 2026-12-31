from pathlib import Path

from semantic_router import Route, RouteLayer
from semantic_router.encoders import HuggingFaceEncoder
import pandas as pd

encoder = HuggingFaceEncoder(name = "sentence-transformers/all-MiniLM-L6-v2")
faq_path = Path(__file__).parent / "resources/printerpix_faqs.csv"
faq_questions = pd.read_csv(faq_path)["question"].dropna().tolist()
faq = Route(
    name="faq",
    utterances=
        # gift advice
      faq_questions,
)

sql = Route(
    name="sql",
    utterances=[
        "Show me top 3 highest selling gifts",
        "What are the best selling products?",
        "Show me the most popular products",
        "What is the price of canvas prints?",
        "Show me lowest price gifts",
        "Show me gifts from 100 to 500 AED",
        "Products under 100 AED",
        # ratings and discounts
        "Show me the top rated gifts",
        "Which products have the biggest discount?",
    ],
)

routerLayer = RouteLayer(routes=[faq,sql],encoder=encoder)

if __name__ == "__main__":
    print(routerLayer("What is your policy on defective product").name)
    print(routerLayer("What is the price of canvas prints?").name)