from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from utils.predictor import predict_disease, get_analytics_data
import os
from datetime import timedelta

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'
app.permanent_session_lifetime = timedelta(hours=2)

# Database initialization
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT UNIQUE NOT NULL,
                  email TEXT UNIQUE NOT NULL,
                  password TEXT NOT NULL)''')
    
    # Patients table
    c.execute('''CREATE TABLE IF NOT EXISTS patients
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  age INTEGER,
                  bmi REAL,
                  blood_pressure INTEGER,
                  sugar_level INTEGER,
                  cholesterol INTEGER,
                  has_disease INTEGER,
                  risk_score REAL,
                  confidence REAL,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Home route
@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = c.fetchone()
        conn.close()
        
        if user and check_password_hash(user[3], password):
            session.permanent = True
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error='Invalid username or password')
    
    return render_template('login.html')

# Register route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        hashed_password = generate_password_hash(password)
        
        try:
            conn = sqlite3.connect('database.db')
            c = conn.cursor()
            c.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                     (username, email, hashed_password))
            conn.commit()
            conn.close()
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            return render_template('register.html', error='Username or email already exists')
    
    return render_template('register.html')

# Logout route
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    age = float(request.form['age'])
    bmi = float(request.form['bmi'])
    blood_pressure = float(request.form['blood_pressure'])
    sugar_level = float(request.form['sugar_level'])
    cholesterol = float(request.form['cholesterol'])
    
    # Get prediction
    result = predict_disease(age, bmi, blood_pressure, sugar_level, cholesterol)
    
    # Save to database
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''INSERT INTO patients 
                 (user_id, age, bmi, blood_pressure, sugar_level, cholesterol, 
                  has_disease, risk_score, confidence)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
              (session['user_id'], age, bmi, blood_pressure, sugar_level, cholesterol,
               result['has_disease'], result['risk_score'], result['confidence']))
    conn.commit()
    conn.close()
    
    return render_template('result.html', result=result)

# Analytics route
@app.route('/analytics')
def analytics():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    analytics_data = get_analytics_data()
    return render_template('chart.html', data=analytics_data)

# API endpoint for chart data
@app.route('/api/chart-data')
def chart_data():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = get_analytics_data()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)