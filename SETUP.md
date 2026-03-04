# AI Attendance System - Setup & Run Guide

## 🚀 Quick Start

### Method 1: Using the Starter Script (Recommended)
```bash
cd c:/Users/Gokul/CascadeProjects/windsurf-project-2
python start.py
```

### Method 2: Manual Start
```bash
cd c:/Users/Gokul/CascadeProjects/windsurf-project-2
pip install -r requirements.txt
python app.py
```

## 📋 Prerequisites

### Required Software:
1. **Python 3.8+** - Download from [python.org](https://python.org)
2. **Git** - For cloning (optional)
3. **Modern Browser** - Chrome, Firefox, Edge, or Safari

### Python Dependencies (auto-installed):
- Flask 2.3.3
- Flask-SQLAlchemy 3.0.5
- OpenCV 4.8.1.78
- face-recognition 1.3.0
- NumPy, Pillow, and other supporting libraries

## 🛠 Installation Steps

### 1. Install Python
```bash
# Verify Python installation
python --version
# Should show Python 3.8 or higher
```

### 2. Navigate to Project Directory
```bash
cd c:/Users/Gokul/CascadeProjects/windsurf-project-2
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python start.py
```

## 🌐 Accessing the System

Once running, open your browser and go to:
- **Local**: http://localhost:5000
- **Network**: http://127.0.0.1:5000

## 🎯 First Time Setup

### 1. Add Employees
1. Go to **Employees** → **Add New Employee**
2. Fill employee details (ID, Name, Department)
3. Click **"Capture Face"** to register face for AI recognition
4. Click **"Add Employee"** to save

### 2. Test Face Recognition
1. Go to **Attendance** section
2. Click **"Start Face Recognition"** for check-in/out
3. Position face in camera
4. System will automatically recognize and mark attendance

## 🔧 Troubleshooting

### Common Issues:

#### Camera Not Working
```bash
# Check browser permissions
# Ensure HTTPS in production
# Try different browser
```

#### Face Recognition Not Working
```bash
# Ensure good lighting
# Position face clearly in camera
# Check if face is properly registered
```

#### Database Issues
```bash
# Delete attendance.db file and restart
python start.py
```

#### Port Already in Use
```bash
# Kill existing process or use different port
python start.py  # Uses port 5000
# Or modify port in start.py
```

### Error Messages:
- **"Working outside of application context"** → Use `python start.py`
- **"Camera access denied"** → Allow camera permissions in browser
- **"No face detected"** → Ensure proper lighting and face position

## 📱 Features Available

### Dashboard
- Total employees count
- Present/Absent statistics
- Recent activity feed
- Quick action buttons

### Employee Management
- Add/Edit/Delete employees
- Face registration with live capture
- Department organization
- Contact information

### Attendance System
- Manual check-in/out
- AI face recognition
- Real-time status updates
- Time calculation

### Reports
- Date-wise attendance
- CSV export functionality
- Print reports
- Statistical charts

### Employee Directory
- Searchable employee list
- Department filtering
- Contact details
- Quick actions

## 🔒 Security Notes

- **Development Mode**: Server runs in debug mode
- **Production**: Use WSGI server (Gunicorn/uWSGI)
- **Database**: SQLite (for development)
- **HTTPS**: Required for camera in production

## 📞 Support

If you encounter issues:

1. **Check console** for error messages
2. **Verify dependencies** are installed
3. **Ensure camera permissions** in browser
4. **Restart server** after changes

## 🎉 Success Indicators

When running successfully, you should see:
```
Starting AI Attendance System...
==================================================
Database tables created successfully!
Face recognition system initialized!
==================================================
Server running on: http://localhost:5000
```

The system is ready when you can access the web interface and see all dashboard elements!
