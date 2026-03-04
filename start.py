#!/usr/bin/env python3
"""
AI Attendance System - Simple Starter
"""

from app import app, db, init_face_system

def create_tables():
    """Create database tables"""
    with app.app_context():
        db.create_all()
        print("Database tables created successfully!")

def main():
    """Main function to run the application"""
    print("Starting AI Attendance System...")
    print("=" * 50)
    
    # Create tables
    create_tables()
    
    # Initialize face recognition system
    try:
        init_face_system()
        print("Face recognition system initialized!")
    except Exception as e:
        print(f"Warning: Face recognition system not available: {e}")
    
    print("=" * 50)
    print("Server running on: http://localhost:5000")
    print("Features available:")
    print("- Employee Management")
    print("- Manual Attendance Tracking")
    print("- Reporting System")
    print("- Employee Directory")
    print("=" * 50)
    print("Press Ctrl+C to stop the server")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    main()
