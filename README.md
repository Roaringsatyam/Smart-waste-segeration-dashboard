EcoTrack - Smart Waste Management System ♻️

EcoTrack is a full-stack AI-powered dashboard designed to modernize waste management for smart cities. It leverages machine learning to classify waste types from images and provides a role-based dashboard for Admins, Workers, and the Public to monitor waste levels, track collection routes, and view environmental impact stats.

🚀 Features

🧠 AI Waste Classification

Upload an image of waste to instantly identify its type (Plastic, Metal, Glass, Paper, Cardboard, Trash).

Provides confidence scores and disposal recommendations (e.g., "Rinse and Recycle").

Powered by a custom-trained TensorFlow/Keras model (MobileNetV2).

📊 Role-Based Dashboards

Admin: Full system overview, real-time bin monitoring map, predictive analytics, and user management.

Worker: "My Tasks" view with daily collection routes and status updates.

Public: Personal contribution stats, community goals, and educational recycling tips.

📈 Smart Analytics

Live Monitoring: Simulated IoT map showing bin fill levels (Normal, Nearing Full, Overflow).

Predictive Charts: Forecasts waste generation trends for the next 7 days.

Impact Tracking: Calculates CO2 saved, trees saved, and energy conserved based on recycling data.

🛠️ Tech Stack

Frontend: HTML5, CSS3, JavaScript (Chart.js for visualizations).

Backend: Python (Flask).

Database: MySQL (Stores user profiles and waste logs).

AI/ML: TensorFlow, Keras, NumPy, Pillow.

Authentication: Flask-Login, Bcrypt.

⚙️ Installation & Setup

Prerequisites

Python 3.10+ installed.

MySQL Server installed and running.

Git (optional, for cloning).

Step 1: Clone the Repository

git clone [https://github.com/yourusername/ecotrack.git](https://github.com/yourusername/ecotrack.git)
cd ecotrack


Step 2: Set Up Virtual Environment

# Windows (Command Prompt)
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate


Step 3: Install Dependencies

pip install flask flask-login flask-bcrypt flask-cors mysql-connector-python tensorflow pillow


Step 4: Configure Database

Open MySQL Workbench.

Create a new schema named ecotrack.

Run the following SQL commands to create the tables:

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'worker', 'public') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE waste_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    waste_type VARCHAR(50) NOT NULL,
    confidence VARCHAR(10),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


Step 5: Update Configuration

Open app.py and find the get_db_connection function. Update the password field with your MySQL root password:

password="YOUR_MYSQL_PASSWORD" 


🚀 Running the App

Ensure your virtual environment is active ((venv)).

Run the Flask server:

python app.py


Open your browser and go to:
http://127.0.0.1:5000

📸 Usage Guide

Sign Up: Create a new account. Choose "Admin" for full access.

Dashboard: View the live stats. (Note: Stats update based on your database activity).

AI Classification: Go to the classification tab, upload an image of waste, and see the result.

Dark Mode: Click the moon icon in the top right to toggle themes.

🤝 Contributing

Contributions are welcome! Please fork the repository and submit a pull request.

📄 License

This project is licensed under the MIT License.