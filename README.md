# Pix Chatbot

An e-commerce chatbot for Printerpix products, built with Streamlit. It answers FAQs from a CSV file and product questions (price, bestsellers, ratings, discounts) from a product database.

## How it works

```mermaid
flowchart LR
    U[User question] --> R{Semantic router}
    R -->|faq| F[ChromaDB search] --> L[Groq LLM] --> A[Answer]
    R -->|sql| S[SQL chain] --> D[(Product database)] --> A
```

- **Router:** `semantic-router` compares the question with example utterances. FAQ examples are read from the CSV.
- **FAQ chain:** ChromaDB finds the 2 closest questions, and the Groq model answers from their answers.
- **SQL chain:** turns product questions into SQL queries on the `products` table.

## Tech stack

Python, Streamlit, ChromaDB, Sentence Transformers (`all-MiniLM-L6-v2`), Semantic Router, Groq, pandas.

## Project structure

```
project-ecommerce-tool/
├── app/
│   ├── main.py        # Streamlit chat interface
│   ├── router.py      # Routes questions to FAQ or SQL
│   ├── faq.py         # FAQ retrieval and answering
│   ├── sql.py         # Product queries
│   ├── resources/
│   │   └── printerpix_faqs.csv
│   └── .env
├── web-scrapping/     # Product data collection
└── requirements.txt
```

## Setup

1. Create and activate a virtual environment (Windows PowerShell):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install the dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create `app/.env`:

   ```
   GROQ_API_KEY=your_api_key
   GROQ_MODEL=your_model_name
   ```

4. Run the app from the project folder:

   ```powershell
   streamlit run app/main.py
   ```

## Example questions

- What is a good gift for a couple?
- Show me the top 3 highest selling gifts
- Show me lowest price gifts
- Show me gifts from 100 to 500 AED

## Updating FAQs

Add rows to `app/resources/printerpix_faqs.csv` with the columns `question` and `answer`, then restart Streamlit.

## Limitations

- Questions that don't closely match a route may be answered incorrectly or not at all.
- Product details reflect the data at the time it was collected, so check the website for current prices.
