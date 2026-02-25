# 🚢 Titanic Dataset Chat Agent
An interactive full-stack data analysis chatbot that processes natural language queries and generates statistical insights with dynamic visualizations using the Titanic dataset.

This project demonstrates API development, data analysis, and frontend-backend integration.

---

## 🌟 Project Highlights

✔ Natural Language Query Handling  
✔ Statistical Data Analysis using Pandas  
✔ Automated Data Visualizations (Matplotlib)  
✔ REST API built with FastAPI  
✔ Interactive UI built with Streamlit  
✔ Modular Backend-Frontend Architecture  

---

## 🏗 Architecture Overview

User (Streamlit UI)  
        ↓  
FastAPI Backend (REST API)  
        ↓  
Pandas Data Processing  
        ↓  
Matplotlib Visualization  
        ↓  
Response (Text + Chart)  

---

## 🛠 Tech Stack

- Python 3.11  
- FastAPI  
- Uvicorn  
- Pandas  
- Matplotlib  
- Streamlit  

---

## 📂 Project Structure


titanic-data-chatbot/
│
├── backend/
│ ├── main.py # FastAPI application
│ ├── titanic_data.csv # Dataset
│
├── frontend/
│ ├── app.py # Streamlit chatbot UI
│
├── requirements.txt
└── README.md


---

## ⚙️ Backend – FastAPI

The backend is responsible for:

- Loading the Titanic dataset
- Processing natural language queries
- Performing statistical computations
- Generating charts
- Returning structured JSON responses

### ▶ Run Backend

```bash
cd backend
python -m uvicorn main:app --reload

Backend runs at:

http://127.0.0.1:8000
🎨 Frontend – Streamlit

The frontend provides:

Chat-style interface

Question submission to backend

Display of textual answers

Rendering of dynamic visualizations

▶ Run Frontend
cd frontend
streamlit run app.py

Frontend runs at:

http://localhost:8501
📊 Example Queries Supported

What percentage of passengers were male?

Show me a histogram of passenger ages.

What was the average ticket fare?

How many passengers embarked from each port?

Show survival count by class.

📦 Installation

Clone repository:

git clone https://github.com/yourusername/titanic-data-chatbot.git
cd titanic-data-chatbot

Install dependencies:

pip install -r requirements.txt
🧠 Key Learning Outcomes

REST API development with FastAPI

Data manipulation using Pandas

Visualization with Matplotlib

Frontend-backend communication

Handling user queries dynamically

Structuring full-stack Python projects

🚀 Future Improvements

Add machine learning survival prediction model

Improve NLP understanding for dynamic queries

Deploy on cloud (Render / Railway / Streamlit Cloud)

Add authentication & user session handling

👨‍💻 Author

Attar Ansari
Project – Titanic Data Chatbot
