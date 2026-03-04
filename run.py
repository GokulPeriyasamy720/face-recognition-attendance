#!/usr/bin/env python3
"""
AI Attendance System - Main Entry Point

This script starts the Flask application for the AI Attendance System.
Make sure to install all dependencies before running:
    pip install -r requirements.txt

Usage:
    python run.py
"""

import os
import sys
from app import app, db

def create_tables():
    """Create database tables if they don't exist"""
    try:
        with app.app_context():
            db.create_all()
            print("Database tables created successfully!")
    except Exception as e:
        print(f"Error creating database tables: {e}")
        raise

def main():
    """Main function to run the application"""
    print("Starting AI Attendance System...")
    print("=" * 50)
    
    # Create tables if they don't exist
    try:
        from app import init_db
        init_db()
        print("Database initialized successfully!")
    except Exception as e:
        print(f"Error initializing database: {e}")
        sys.exit(1)
    
    # Get configuration
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print(f"Server will run on: http://{host}:{port}")
    print(f"Debug mode: {debug}")
    print("=" * 50)
    print("Features available:")
    print("- Face Recognition Attendance")
    print("- Employee Management")
    print("- Real-time Check-in/Check-out")
    print("- Comprehensive Reports")
    print("- Employee Directory")
    print("=" * 50)
    print("Press Ctrl+C to stop the server")
    print()
    
    try:
        app.run(host=host, port=port, debug=debug)
    except KeyboardInterrupt:
        print("\nShutting down the server...")
        sys.exit(0)
    except Exception as e:
        print(f"Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
