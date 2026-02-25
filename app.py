import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🚢 Titanic Data Chatbot")

# Load dataset
df = pd.read_csv("backend/titanic_data.csv")

user_question = st.text_input("Ask a question about the Titanic dataset:")

if user_question:

    q = user_question.lower()

    # Male percentage
    if "male" in q and "percentage" in q:
        total = len(df)
        male_count = len(df[df["Sex"] == "male"])
        percentage = (male_count / total) * 100

        st.write(f"{percentage:.2f}% of passengers were male.")

        st.bar_chart(df["Sex"].value_counts())

    # Histogram of age
    elif "histogram" in q and "age" in q:
        st.write("Histogram of passenger ages:")
        fig, ax = plt.subplots()
        df["Age"].dropna().plot(kind="hist", bins=20, ax=ax)
        st.pyplot(fig)

    # Average fare
    elif "average" in q and "fare" in q:
        avg_fare = df["Fare"].mean()
        st.write(f"The average ticket fare was {avg_fare:.2f}.")

    # Embarkation
    elif "embark" in q or "port" in q:
        st.write("Passenger count by embarkation port:")
        st.bar_chart(df["Embarked"].value_counts())

    else:
        st.write("I can answer about gender, age, fare, or embarkation.")
