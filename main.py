import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import matplotlib.pyplot as plt
import io
import base64

from dotenv import load_dotenv

# Load env
load_dotenv()

# Load Titanic dataset
df = pd.read_csv("titanic_data.csv")

# Initialize FastAPI
app = FastAPI(title="Titanic AI Chat Agent")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

# Request model
class Query(BaseModel):
    question: str

# Helper: plot to base64
def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return img_base64

# Tool 1: Data Analysis Tool
def analyze_data_tool(question):
    import matplotlib.pyplot as plt
    import io
    import base64

    q = question.lower()

    # 1️⃣ Percentage of male passengers
    if "male" in q and "percentage" in q:
        total = len(df)
        male_count = len(df[df["Sex"] == "male"])
        percentage = (male_count / total) * 100

        answer = f"{percentage:.2f}% of passengers were male."

        gender_counts = df["Sex"].value_counts()

        plt.figure()
        gender_counts.plot(kind="bar")
        plt.title("Gender Distribution")

    # 2️⃣ Histogram of passenger ages
    elif "histogram" in q and "age" in q:
        answer = "Here is the histogram of passenger ages."

        plt.figure()
        df["Age"].dropna().plot(kind="hist", bins=20)
        plt.title("Age Distribution")

    # 3️⃣ Average ticket fare
    elif "average" in q and "fare" in q:
        avg_fare = df["Fare"].mean()
        answer = f"The average ticket fare was {avg_fare:.2f}."

        plt.figure()
        df["Fare"].plot(kind="hist", bins=20)
        plt.title("Fare Distribution")

    # 4️⃣ Passengers embarked from each port
    elif "embark" in q or "port" in q:
        embark_counts = df["Embarked"].value_counts()
        answer = "Passenger count by embarkation port:\n" + str(embark_counts)

        plt.figure()
        embark_counts.plot(kind="bar")
        plt.title("Passengers by Embarkation Port")

    else:
        return "I can answer about gender, age, fare, or embarkation.", None

    # Convert plot to base64 image
    buffer = io.BytesIO()
    plt.savefig(buffer, format="png")
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode("utf-8")
    plt.close()

    return answer, image_base64


# Define LangChain tools


@app.post("/ask")
def ask(query: Query):
    answer, image_base64 = analyze_data_tool(query.question)
    return {"answer": answer, "image": image_base64}
