import pandas as pd
from langchain_core.documents import Document
from langchain_core.runnables import RunnableLambda
from langchain_community.retrievers import BM25Retriever

def rows_to_documents(df):
    documents = []

    for index, row in df.iterrows():
        details = [
            f"{column}: {value}"
            for column, value in row.items()
            if not pd.isna(value)
        ]

        documents.append(
            Document(
                page_content="\n".join(details),
                metadata={"csv_row":index+2}
            )
        )
    return documents

def build_retrieval(documents,question):

    def cleaning(text):
        return text.strip().lower()

    cleaner = RunnableLambda(cleaning)
    retriever = BM25Retriever.from_documents(
        documents,
        preprocess_func=lambda text: text.lower().split(),k=4
    )

    pipeline = cleaner | retriever

    return pipeline.invoke(question)

     