import os
import numpy as np
from PIL import Image
from io import BytesIO
from flask import Flask, request, jsonify, render_template, redirect, url_for, flash, session
from flask_cors import CORS
import mysql.connector
from datetime import datetime
from flask_bcrypt import Bcrypt 
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user

# --- CONFIGURATION ---
app = Flask(__name__)
app.config['SECRET_KEY'] = 'ecotrack_secret_key_123' # Change this for production security
CORS(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

# --- DATABASE CONNECTION ---
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1004", # <--- REPLACE THIS WITH YOUR PASSWORD
            database="ecotrack"
        )
        return conn
    except Exception as e:
        print(f"Database Connection Error: {e}")
        return None

# --- NEW: Helper to Get Real Stats from DB ---
def get_waste_stats():
    conn = get_db_connection()
    stats = {
        'cardboard': 0,
        'glass': 0,
        'metal': 0,
        'paper': 0,
        'plastic': 0,
        'trash': 0
    }
    
    if not conn:
        return stats

    try:
        cursor = conn.cursor()
        # Count occurrences of each waste_type
        query = "SELECT waste_type, COUNT(*) FROM waste_logs GROUP BY waste_type"
        cursor.execute(query)
        results = cursor.fetchall()
        
        for row in results:
            waste_type = row[0].lower()
            count = row[1]
            if waste_type in stats:
                stats[waste_type] = count
                
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error fetching stats: {e}")
        
    return stats

# --- USER LOADER (Flask-Login) ---
class User(UserMixin):
    def __init__(self, id, username, role):
        self.id = id
        self.username = username
        self.role = role

@login_manager.user_loader
def load_user(user_id):
    conn = get_db_connection()
    if not conn: return None
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user_data = cursor.fetchone()
        if user_data:
            return User(id=user_data['id'], username=user_data['username'], role=user_data['role'])
    except:
        pass
    finally:
        if conn: conn.close()
    return None

# --- AI MODEL SETUP ---
print("Loading AI Model...")
try:
    from tensorflow import keras
    model = keras.models.load_model('waste_model.h5')
    print("SUCCESS: AI Model loaded.")
except Exception as e:
    print(f"WARNING: AI Model NOT loaded. Error: {e}")
    model = None

IMG_HEIGHT = 224
IMG_WIDTH = 224
class_names = ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']

def preprocess_image(img_file):
    try:
        img = Image.open(BytesIO(img_file.read())).convert('RGB')
        img = img.resize((IMG_HEIGHT, IMG_WIDTH))
        img_array = np.array(img)
        # Add batch dimension (1, 224, 224, 3)
        return np.expand_dims(img_array, axis=0)
    except Exception as e:
        print(f"Image Processing Error: {e}")
        return None

# --- ROUTES ---

@app.route('/')
def home():
    # If logged in, go to dashboard, else go to login
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated: return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            user_data = cursor.fetchone()
            conn.close()
            
            if user_data and bcrypt.check_password_hash(user_data['password_hash'], password):
                user = User(id=user_data['id'], username=user_data['username'], role=user_data['role'])
                login_user(user)
                return redirect(url_for('dashboard'))
            else:
                flash('Login Failed. Please check your username and password.', 'danger')
        else:
            flash('Database connection failed.', 'danger')
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated: return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')
        
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        
        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)", 
                               (username, hashed_password, role))
                conn.commit()
                conn.close()
                flash('Account created successfully! Please log in.', 'success')
                return redirect(url_for('login'))
            except mysql.connector.Error as err:
                if err.errno == 1062: # Duplicate entry code
                    flash('Username already exists. Please choose another.', 'danger')
                else:
                    flash(f'Error: {err}', 'danger')
                conn.close()
        else:
            flash('Database connection failed.', 'danger')

    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('index.html')

# --- API: GET DASHBOARD DATA (Role-Based & REAL DATA) ---
@app.route('/get_dashboard_data')
@login_required
def get_dashboard_data():
    role = current_user.role
    
    # 1. Get Real Stats from Database
    real_stats = get_waste_stats()
    
    # Calculate totals for dashboard categories
    total_biodegradable = 0 # We don't have "organic" in standard dataset, using 0 for now or mapping 'paper'/'cardboard' if you prefer
    total_recyclable = real_stats['plastic'] + real_stats['glass'] + real_stats['metal'] + real_stats['paper'] + real_stats['cardboard']
    total_non_recyclable = real_stats['trash']
    total_hazardous = 0 # Standard dataset doesn't have hazardous
    
    # Base structure
    response_data = {
        'username': current_user.username,
        'role': role,
        'menu': [],
        'stats': [],
        'insight': '',
        'show_tasks': False
    }

    # Logic for different roles
    if role == 'admin':
        response_data['menu'] = ['dashboard', 'classification', 'analytics', 'monitoring', 'reports', 'alerts', 'impact', 'settings']
        # Use REAL data here
        response_data['stats'] = [
            {'label': 'Biodegradable', 'value': total_biodegradable, 'unit': 'items collected', 'icon': 'fa-leaf', 'color': 'bg-green'},
            {'label': 'Recyclable', 'value': total_recyclable, 'unit': 'items collected', 'icon': 'fa-recycle', 'color': 'bg-blue'},
            {'label': 'Non-Recyclable', 'value': total_non_recyclable, 'unit': 'items collected', 'icon': 'fa-trash', 'color': 'bg-orange'},
            {'label': 'Hazardous', 'value': total_hazardous, 'unit': 'items collected', 'icon': 'fa-radiation', 'color': 'bg-red'}
        ]
        response_data['insight'] = f'System Overview: {total_recyclable} recyclable items collected so far.'

    elif role == 'worker':
        response_data['menu'] = ['dashboard', 'classification', 'monitoring', 'alerts']
        response_data['show_tasks'] = True
        # Workers might still see real global stats or their own task stats. Keeping dummy task stats for now.
        response_data['stats'] = [
            {'label': 'Tasks Completed', 'value': '12/15', 'unit': 'bins cleared', 'icon': 'fa-check-circle', 'color': 'bg-green'},
            {'label': 'Pending Route', 'value': '3', 'unit': 'zones remaining', 'icon': 'fa-route', 'color': 'bg-blue'},
            {'label': 'Issues Reported', 'value': '1', 'unit': 'bin damaged', 'icon': 'fa-exclamation-circle', 'color': 'bg-orange'}
        ]
        response_data['insight'] = 'Route Update: Heavy traffic reported on Market Street. Prioritize Zone 2 collection.'

    elif role == 'public':
        response_data['menu'] = ['dashboard', 'classification', 'monitoring', 'reports', 'impact']
        # Public sees community totals (REAL DATA)
        response_data['stats'] = [
            {'label': 'My Contribution', 'value': '0', 'unit': 'items recycled', 'icon': 'fa-hand-holding-heart', 'color': 'bg-green'}, # User specific stats would require more DB work
            {'label': 'Community Total', 'value': total_recyclable + total_non_recyclable, 'unit': 'items collected', 'icon': 'fa-users', 'color': 'bg-blue'},
            {'label': 'Points Earned', 'value': '0', 'unit': 'eco-credits', 'icon': 'fa-star', 'color': 'bg-yellow'}
        ]
        response_data['insight'] = 'Tip of the Day: Rinse your milk cartons before recycling to prevent contamination!'

    return jsonify(response_data)

# --- API: AI PREDICTION ---
@app.route('/predict', methods=['POST'])
@login_required
def predict():
    if not model: return jsonify({'error': 'AI Model is not loaded on server.'}), 500
    
    file = request.files.get('file')
    if not file: return jsonify({'error': 'No file uploaded'}), 400
    
    img = preprocess_image(file)
    if img is None: return jsonify({'error': 'Invalid image format'}), 400
    
    # Run prediction
    prediction = model.predict(img)
    score = np.max(prediction[0])
    class_index = np.argmax(prediction[0])
    predicted_class = class_names[class_index]
    confidence = f"{score * 100:.2f}%"
    
    # Save log to database
    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            sql = "INSERT INTO waste_logs (waste_type, confidence) VALUES (%s, %s)"
            cursor.execute(sql, (predicted_class, confidence))
            conn.commit()
            conn.close()
            print(f"Logged to DB: {predicted_class} ({confidence})")
        except Exception as e:
            print(f"DB Save Error: {e}")

    return jsonify({
        'prediction': predicted_class,
        'confidence': confidence
    })

if __name__ == '__main__':
    print("--- Starting EcoTrack Server on http://127.0.0.1:5000 ---")
    app.run(host='0.0.0.0', port=5000, debug=True)