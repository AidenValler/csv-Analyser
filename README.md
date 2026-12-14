# CSV Analyzer

A Streamlit app for exploring CSV files with Pandas and asking questions about the data using Google Gemini.

## How it works

Upload a CSV to preview its rows, inspect column types, and check for missing values. Pandas calculates the mean, sum, standard deviation, minimum, and maximum for numeric columns.

For Q&A, the app sends your question and the full uploaded CSV to Gemini. This works best with small datasets. The backend also includes a BM25 retriever for keyword searches over individual rows.

## Project structure

```text
app.py                  Streamlit interface, statistics, and Gemini Q&A
backend.py              CSV row conversion and BM25 retrieval
sample_data/sample.csv   Sample electronics inventory
.env.example            API key template
README.md               Setup and usage
```

## Run locally

From the project folder, install the dependencies:

```bash
python -m pip install streamlit pandas python-dotenv langchain-core langchain-community langchain-google-genai rank-bm25
```

Copy `.env.example` to `.env` in the same folder as `app.py`. On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Set `GOOGLE_API_KEY` in your local `.env` to your Gemini API key. Keep `.env` out of GitHub.

Start the app:

```bash
python -m streamlit run app.py
```

To try it, upload `sample_data/sample.csv` and ask: “What is the price and stock of the Wireless Mouse?”