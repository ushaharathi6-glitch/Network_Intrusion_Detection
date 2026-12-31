# 🛡️ UniShield AI – AI-Based Network Intrusion Detection System

### CODTECH Machine Learning Internship – Network Intrusion Detection

## 📌 Project Information

| Field | Details |
|---|---|
| Intern Name | Basina Harathi |
| Intern ID | CIS153 |
| Internship Domain | Machine Learning |
| Project Name | UniShield AI |
| Project Type | Network Intrusion Detection |
| Project Level | Advanced |
| Dataset | NSL-KDD |
| Status | Completed |

## 📖 Project Overview

UniShield AI is an intelligent network security monitoring system that uses Machine Learning to identify normal and suspicious network traffic.

It uses the NSL-KDD dataset to train machine learning models that classify network traffic into normal and attack categories.

The system also includes a university student attendance portal and an admin dashboard to monitor login activities, detect repeated failed login attempts and display security alerts.

## 🎯 Project Objectives

- Detect suspicious network traffic using Machine Learning.
- Classify network records as normal or attack.
- Train and compare Decision Tree and Random Forest algorithms.
- Monitor student portal login activities.
- Detect repeated failed login attempts.
- Generate security alerts for suspicious login patterns.
- Integrate the trained ML model with a Flask backend.
- Build an interactive security monitoring dashboard.

## 🛠️ Technologies Used

- **Language:** Python
- **ML Framework:** Scikit-learn
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn, Joblib
- **Backend:** Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Dataset:** NSL-KDD
- **Tools:** Google Colab, VS Code, GitHub

## ⚙️ Project Workflow

1. **Dataset Collection:** Load the NSL-KDD network traffic dataset.
2. **Data Preprocessing:** Clean the data and convert categorical features into numerical values.
3. **Feature Selection:** Separate network traffic features from target labels.
4. **Model Training:** Train Decision Tree and Random Forest classifiers.
5. **Model Evaluation:** Compare models using accuracy, precision, recall and F1-score.
6. **Model Saving:** Save the selected trained model using Joblib.
7. **Backend Integration:** Load the ML model into the Flask application.
8. **Security Monitoring:** Monitor login activities and identify repeated failed login attempts.
9. **Dashboard:** Display security alerts and network monitoring information.

## 🏗️ Project Architecture

```text
             USER
               |
               v
       UNIVERSITY PORTAL
               |
               v
         FLASK BACKEND
               |
       +-------+-------+
       |               |
       v               v
  LOGIN MONITORING   NETWORK DATA
       |               |
       v               v
  FAILED LOGIN      DATA PREPROCESSING
  DETECTION             |
       |                v
       v           ML DETECTION MODEL
  SECURITY ALERTS       |
       |          +-----+-----+
       |          |           |
       |          v           v
       |      DECISION     RANDOM
       |       TREE        FOREST
       |          |           |
       |          +-----+-----+
       |                |
       |                v
       |         TRAFFIC CLASSIFICATION
       |                |
       +-------+--------+
               |
               v
        ADMIN DASHBOARD
               |
               v
       SECURITY MONITORING
```

## 🚀 Features

- Machine Learning-based network traffic classification.
- Decision Tree and Random Forest model comparison.
- Normal and attack traffic identification.
- Student login authentication.
- Password hashing for secure credential storage.
- Failed login activity monitoring.
- Brute-force login pattern detection.
- Automatic security alert generation.
- Admin-protected dashboard APIs.
- Network traffic statistics monitoring.
- Flask-based ML prediction API.

## 🧠 Machine Learning Model Architecture

Two supervised machine learning algorithms are used.

| Model | Configuration |
|---|---|
| Decision Tree | Maximum depth: 20 |
| Random Forest | 100 estimators |
| Random Forest Depth | Maximum depth: 25 |
| Random State | 42 |
| Target Classes | Normal and Attack |

**Target Classification:**

| Class | Label |
|---|---:|
| Normal Traffic | 0 |
| Attack Traffic | 1 |

## 🔍 Security Detection Mechanism

The application monitors repeated failed login attempts.

| Condition | Action |
|---|---|
| Successful login | Record login activity |
| Failed login | Record failed attempt |
| 4 failed attempts within 5 minutes | Generate HIGH security alert |
| Repeated suspicious attempts | Monitor and display alert |

**Alert Type:** BRUTE_FORCE_ATTEMPT

## 📊 Model Evaluation

The ML model is evaluated using the following metrics:

| Metric | Purpose |
|---|---|
| Accuracy | Overall correct predictions |
| Precision | Correctness of attack predictions |
| Recall | Ability to identify actual attacks |
| F1-Score | Balance between precision and recall |
| Confusion Matrix | Correct and incorrect classifications |

**Model Testing Results**

| Metric | Result |
|---|---|
| Selected Model | Add actual result |
| Validation Accuracy | Add actual result |
| Test Accuracy | Add actual result |
| Precision | Add actual result |
| Recall | Add actual result |
| F1-Score | Add actual result |

*Note: Update this table using the actual Google Colab evaluation output. Do not use sample predictions as model accuracy.*

## ▶️ How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/ushaharathi6-glitch/Network_Intrusion_Detection
cd UniShield_AI
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the virtual environment**

```powershell
.\venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Start the Flask backend**

```bash
cd backend
python app.py
```

**6. Open the application**

```text
Student Portal:
http://127.0.0.1:5000/

Admin Dashboard:
http://127.0.0.1:5000/admin_dashboard
```

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/login` | Authenticate portal users |
| GET | `/api/me` | Get logged-in student information |
| POST | `/api/logout` | Log out the current user |
| GET | `/api/admin/activity` | View login activities |
| GET | `/api/admin/alerts` | View security alerts |
| GET | `/api/admin/network-stats` | Get network statistics |
| POST | `/api/admin/ml-detect` | Classify supplied network features |

*Admin endpoints require an authenticated admin session.*

## 📸 Screenshots

Add your actual project screenshots:

- Student Portal Homepage
- Student Login Page
- Student Dashboard
- Admin Security Dashboard
- Security Alert Notifications
- Network Traffic Monitoring
- ML Model Evaluation
- Confusion Matrix

## 📚 Learning Outcomes

- Learned network intrusion detection concepts.
- Understood the NSL-KDD dataset.
- Learned data preprocessing and feature encoding.
- Implemented Decision Tree and Random Forest classifiers.
- Evaluated ML models using classification metrics.
- Learned to save and load trained models using Joblib.
- Developed Flask APIs for ML integration.
- Implemented login monitoring and security alerts.
- Integrated frontend, backend and database components.

## 🔮 Future Enhancements

- Integrate real-time network traffic collection.
- Extract network features automatically for ML prediction.
- Integrate tools such as Suricata for network monitoring.
- Improve attack detection using advanced ML algorithms.
- Add live security alert notifications.
- Develop advanced network traffic analytics.
- Deploy the application on a secure server.

## 👩‍💻 Developed By

Basina Harathi
