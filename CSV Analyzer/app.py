# Importing required modules

import streamlit as st
import pandas as pd
from google import genai
from backend import rows_to_documents, build_retrieval
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# Making Window
load_dotenv()

st.header("CSV Analyser")

# Importing csv file and displaying starting results

st.subheader("Browse CSV")
file = st.file_uploader("",type = ["csv"])

if file is not None:

    df = pd.read_csv(file)

    st.subheader("Database Preview")
    
    dataframe = st.dataframe(df)

    st.subheader("Basic Information")

    st.write("Rows :",df.shape[0])
    st.write("Columns :",df.shape[1])
    st.write("Data Types:",df.dtypes.astype(str))
    st.write("Nan Values :",df.isna().sum())
    st.write("Duplicate Rows:", df.duplicated().sum())

    st.subheader("Operations")

    st.write("Average :",df.mean(numeric_only=True))
    st.write("Sum :", df.sum(numeric_only=True))
    st.write("Standard Deviation :", df.std(numeric_only=True))
    st.write("Max Value:", df.max(numeric_only=True))
    st.write("Min Value :", df.min(numeric_only=True))
    
    model = ChatGoogleGenerativeAI(
        model = "gemini-3.1-flash-lite",
        temperature = 0,
        max_output_tokens = 300
    )

    st.subheader("Questions from your csv")
    question = st.text_input("Write your question here")

    if st.button("Ask") and question:
        documents = rows_to_documents(df)
        matches = build_retrieval(documents, question)

        content =  df.to_csv(index=False)
        prompt = (
            """Answer using the CSV file ONLY.
            iF the y don't contain the answer, say so\n\n
            """
            f"CSV rows:\n{content}"
            f"\nQuestion:{question}"
        )

        response = model.invoke(prompt)
        st.write(response.content[0]["text"])