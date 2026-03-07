![Smart-waste](smart.png)
# ♻️ Smart Waste Segregation Dashboard

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange?logo=scikitlearn)
![React](https://img.shields.io/badge/Frontend-React-blue?logo=react)
![REST API](https://img.shields.io/badge/API-REST-green)
![License](https://img.shields.io/badge/License-MIT-green)

An **AI-powered waste segregation dashboard** that classifies waste into different categories and visualizes results through an interactive dashboard.

This project helps improve **waste management efficiency** by automatically identifying waste types using machine learning and presenting insights through a web dashboard.

---

# 📌 Table of Contents

- Overview  
- Problem Statement  
- Features  
- Tech Stack  
- Dataset  
- Machine Learning Workflow  
- Project Structure  
- Installation Guide  
- Running the Project  
- Example Output  
- Future Improvements  
- Applications  
- Author  
- License  

---

# 🌍 Overview

Waste management is a major challenge in modern cities.

Manual waste segregation is:

- Slow
- Expensive
- Error-prone

This project introduces an **AI-powered system** that automatically classifies waste and displays results on an interactive dashboard.

The system categorizes waste into:

- Organic Waste
- Recyclable Waste
- Hazardous Waste

Using machine learning, the system improves **waste sorting efficiency and sustainability**.

---

# ❗ Problem Statement

Traditional waste management systems rely heavily on manual sorting.

This leads to:

- Improper waste segregation
- Environmental pollution
- Increased recycling costs

This project uses **machine learning and data visualization** to automate waste classification and provide useful analytics.

---

# ✨ Features

✔ Machine learning based waste classification  
✔ Automatic segregation of waste types  
✔ Interactive dashboard visualization  
✔ Backend API integration  
✔ Real-time analytics dashboard  
✔ Modular and scalable architecture  

---

# 🛠 Tech Stack

## Programming Languages

- Python
- JavaScript

## Frontend

- React.js
- HTML
- CSS

## Backend

- Python
- REST APIs

## Machine Learning Libraries

- Scikit-learn
- Pandas
- NumPy

## Tools

- Visual Studio Code
- Git
- GitHub

---

# 📊 Dataset

The dataset contains waste classification data used to train the machine learning model.

### Waste Categories

| Category | Description |
|--------|-------------|
| Organic Waste | Biodegradable waste such as food and plants |
| Recyclable Waste | Materials that can be reused such as plastic, paper, and metal |
| Hazardous Waste | Dangerous materials like chemicals and batteries |

### Dataset Features

- Waste category labels
- Waste type attributes
- Classification input features

---

# ⚙️ Machine Learning Workflow

The project follows a machine learning pipeline:

1️⃣ Data Collection  
2️⃣ Data Preprocessing  
3️⃣ Feature Engineering  
4️⃣ Train-Test Split  
5️⃣ Model Training  
6️⃣ Model Evaluation  
7️⃣ Waste Classification  

---

# 🤖 Machine Learning Models Used

Algorithms evaluated:

- Decision Tree
- Random Forest
- K-Nearest Neighbors

The model with the best performance was selected for waste classification.

---

# 📈 Model Performance

After preprocessing and tuning:

- Classification Accuracy: **~88–92%**
- Dataset samples used for training

Evaluation metrics used:

- Accuracy
- Confusion Matrix
- Cross Validation

---

# 📂 Project Structure

```
Smart-waste-segeration-dashboard/

│
├── dataset/
│   └── waste_data.csv
│
├── backend/
│   └── waste_classifier.py
│
├── frontend/
│   └── react_dashboard/
│
├── requirements.txt
│
└── README.md
```

---

# 💻 Installation Guide

Follow these steps to run the project.

---

## Step 1 — Install Python

Download Python:

https://www.python.org/downloads/

Verify installation:

```
python --version
```

---

## Step 2 — Install Node.js (for React frontend)

Download Node.js:

https://nodejs.org

Verify installation:

```
node -v
npm -v
```

---

## Step 3 — Clone the Repository

Open terminal and run:

```
git clone https://github.com/Satyamsin004/Smart-waste-segeration-dashboard
```

---

## Step 4 — Open Project in VS Code

Open **Visual Studio Code**

Go to:

```
File → Open Folder
```

Select the project folder.

---

## Step 5 — Install Python Dependencies

Inside the terminal run:

```
pip install -r requirements.txt
```

---

## Step 6 — Install Frontend Dependencies

Navigate to frontend folder:

```
cd frontend
npm install
```

---

# ▶️ Running the Project

Start backend server:

```
python waste_classifier.py
```

Start React dashboard:

```
npm start
```

Open browser:

```
http://localhost:3000
```

---

# 🧪 Example Output

Example waste classification:

Input:

```
Plastic bottle
```

Output:

```
Category: Recyclable Waste
```

The dashboard will visualize classification results and analytics.

---

# 🚀 Future Improvements

- Add deep learning image classification
- Integrate IoT smart bins
- Deploy system to cloud platforms
- Real-time waste monitoring system
- Smart city integration

---

# 🌍 Applications

- Smart city waste management
- Recycling optimization systems
- Environmental sustainability projects
- Smart waste bins

---

# 👨‍💻 Author

**Satyam Kumar**

Computer Science and Design Engineering  
Atria Institute of Technology

GitHub  
https://github.com/Satyamsin004

LinkedIn  
https://www.linkedin.com/in/satyam-kumar-020283248

---

# 📜 License

This project is open source and available under the **MIT License**.
