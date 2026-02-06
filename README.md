# 🧠 HR Attrition Analytics Platform

A **production‑ready end‑to‑end Machine Learning + Analytics web application** that predicts employee attrition risk, provides HR insights, and supports data‑driven workforce decision‑making.

Built to showcase **Data Analyst, Data Scientist, ML Engineer, and AI Engineer** skills in a single real‑world project.

---

# 🚀 Live Project Capabilities

## 📊 Analytics Dashboard

* Workforce overview KPIs
* Department‑wise attrition trends
* Time‑series attrition analysis
* Attrition heatmaps
* High‑risk employee alerts
* Executive summary insights

## 🤖 Machine Learning Prediction

* Trained scikit‑learn pipeline
* Robust preprocessing with:

  * Missing value handling
  * One‑hot encoding with unknown category safety
  * Feature scaling
* Real‑time **attrition probability prediction**
* Risk visualization using Plotly gauge chart
* HR action recommendations based on risk level

## 👥 HR Management System

* Secure login authentication
* Role‑based access:

  * **Admin** – user creation & system control
  * **HR Manager** – monitoring & analytics
* Password reset functionality
* Prediction logging to database

---

# 🏗️ Project Architecture

```
HR-Attrition-Analytics/
│
├── app/
│   ├── app.py                # Main Streamlit application
│   ├── database/             # SQLite database
│   ├── models/               # Trained ML model
│   ├── utils/                # Helper modules
│   └── assets/               # UI styling / icons
│
├── data/                     # Raw & processed datasets
├── notebooks/                # EDA & model development
├── requirements.txt          # Python dependencies
└── README.md
```

---

# 🧰 Tech Stack

## Programming & ML

* Python
* Pandas, NumPy
* Scikit‑learn
* Joblib

## Visualization

* Plotly
* Streamlit interactive UI

## Backend & Storage

* SQLite database
* Authentication system

## Data Science Workflow

* EDA → Feature Engineering → Model Training → Deployment UI

---

# 📈 Machine Learning Workflow

1. **Data Cleaning & Feature Engineering**
2. **Categorical Encoding + Scaling Pipeline**
3. **Model Training (Logistic Regression / Tree‑based)**
4. **Evaluation using Accuracy, ROC‑AUC, Confusion Matrix**
5. **Saved production model (.pkl)**
6. **Real‑time inference inside Streamlit app**

---

# 🔐 Authentication & Roles

| Role           | Permissions                                |
| -------------- | ------------------------------------------ |
| **Admin**      | Create users, reset passwords, full access |
| **HR Manager** | View dashboards, run predictions           |

---

# 🖥️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/hr-attrition-analytics.git
cd hr-attrition-analytics
```

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Mac/Linux
```

## 3️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

## 4️⃣ Run Application

```bash
streamlit run app/app.py
```

---

# 📊 Example Prediction Output

* Attrition probability gauge
* Risk category:

  * 🟢 Low
  * 🟡 Moderate
  * 🔴 High
* HR recommendation message

---

# 💼 Resume‑Ready Highlights

* Built **end‑to‑end ML deployment project** with UI & authentication
* Designed **feature engineering + preprocessing pipeline** for production inference
* Implemented **interactive HR analytics dashboards**
* Developed **role‑based secure web application**
* Demonstrated **real‑world business impact using ML predictions**

---

# 🔮 Future Enhancements

* SHAP explainability dashboard
* Batch CSV prediction upload
* REST API using FastAPI
* Cloud deployment (AWS / Azure / GCP)
* Automated retraining pipeline

---

# 📜 License

This project is for **educational and portfolio use**.

---

# 🙌 Author

**SK Sivanath**
Aspiring **Data Scientist | ML Engineer | AI Engineer**

* GitHub: [https://github.com/your-username](https://github.com/your-username)
* LinkedIn: [https://linkedin.com/in/your-profile](https://linkedin.com/in/your-profile)

---

⭐ If you found this project useful, please **star the repository**!
