#!/usr/bin/env python3
"""
AI Attendance System - Simple Server Starter
"""

import os
import sys
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Import models after app creation
from app import Employee, Attendance

def create_tables():
    """Create database tables"""
    with app.app_context():
        db.create_all()
        print("Database tables created successfully!")

if __name__ == '__main__':
    print("Creating database tables...")
    create_tables()
    print("Starting server...")
    
    # Import the main app after database setup
    from app import app as main_app
    main_app.run(debug=True, host='0.0.0.0', port=5000)
