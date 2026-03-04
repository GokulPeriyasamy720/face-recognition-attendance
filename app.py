from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import cv2
import numpy as np
import face_recognition
import os
import datetime
import base64
from io import BytesIO
from PIL import Image
import json
from datetime import date, timedelta
import csv
import io

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
CORS(app)

# Database Models
class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    face_encoding = db.Column(db.Text)  # Store as JSON string
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.String(50), db.ForeignKey('employee.employee_id'), nullable=False)
    check_in = db.Column(db.DateTime, nullable=False)
    check_out = db.Column(db.DateTime)
    date = db.Column(db.Date, nullable=False)
    hours_worked = db.Column(db.Float)
    status = db.Column(db.String(20), default='Present')  # Present, Late, Half Day, Absent

# Create database tables
def init_db():
    with app.app_context():
        db.create_all()

class FaceRecognitionSystem:
    def __init__(self):
        self.known_face_encodings = []
        self.known_face_ids = []
        self.load_known_faces()
    
    def load_known_faces(self):
        employees = Employee.query.filter_by(is_active=True).all()
        for employee in employees:
            if employee.face_encoding:
                encoding = json.loads(employee.face_encoding)
                self.known_face_encodings.append(np.array(encoding))
                self.known_face_ids.append(employee.employee_id)
    
    def recognize_face(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
        
        recognized_employee_id = None
        confidence = 0
        
        if len(face_encodings) > 0:
            face_encoding = face_encodings[0]
            
            if len(self.known_face_encodings) > 0:
                matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding, tolerance=0.6)
                face_distances = face_recognition.face_distance(self.known_face_encodings, face_encoding)
                
                if len(face_distances) > 0:
                    best_match_index = np.argmin(face_distances)
                    if matches[best_match_index]:
                        recognized_employee_id = self.known_face_ids[best_match_index]
                        confidence = 1 - face_distances[best_match_index]
        
        return recognized_employee_id, confidence, face_locations

# Initialize face recognition system after app is created
face_system = None

def init_face_system():
    """Initialize face recognition system"""
    global face_system
    with app.app_context():
        face_system = FaceRecognitionSystem()

# Routes
@app.route('/camera_test')
def camera_test():
    return render_template('camera_test.html')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    # Get statistics
    total_employees = Employee.query.filter_by(is_active=True).count()
    today = date.today()
    
    # Get present employees today
    present_today = db.session.query(Attendance.employee_id).filter_by(date=today).distinct().count()
    
    # Get absent employees
    all_employee_ids = [emp.employee_id for emp in Employee.query.filter_by(is_active=True).all()]
    present_employee_ids = [att.employee_id for att in Attendance.query.filter_by(date=today).all()]
    absent_employee_ids = set(all_employee_ids) - set(present_employee_ids)
    absent_today = len(absent_employee_ids)
    
    return render_template('dashboard.html', 
                         total_employees=total_employees,
                         present_today=present_today,
                         absent_today=absent_today)

@app.route('/employees')
def employees():
    employees = Employee.query.filter_by(is_active=True).all()
    return render_template('employees.html', employees=employees)

@app.route('/add_employee', methods=['GET', 'POST'])
def add_employee():
    if request.method == 'POST':
        employee_id = request.form['employee_id']
        name = request.form['name']
        department = request.form['department']
        email = request.form.get('email')
        phone = request.form.get('phone')
        face_data = request.form.get('face_data')
        
        # Check if employee ID already exists
        if Employee.query.filter_by(employee_id=employee_id).first():
            flash('Employee ID already exists!', 'error')
            return redirect(url_for('add_employee'))
        
        employee = Employee(
            employee_id=employee_id,
            name=name,
            department=department,
            email=email,
            phone=phone
        )
        
        # Process face data if provided
        if face_data:
            try:
                import base64
                from io import BytesIO
                from PIL import Image
                import numpy as np
                
                # Decode base64 image
                image_bytes = base64.b64decode(face_data)
                image = Image.open(BytesIO(image_bytes))
                frame = np.array(image)
                
                # Extract face encoding
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                face_locations = face_recognition.face_locations(rgb_frame)
                
                if len(face_locations) > 0:
                    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
                    if len(face_encodings) > 0:
                        face_encoding = face_encodings[0].tolist()
                        employee.face_encoding = json.dumps(face_encoding)
                    else:
                        flash('Face detected but could not extract features. Employee added without face registration.', 'warning')
                else:
                    flash('No face detected in the captured image. Employee added without face registration.', 'warning')
            except Exception as e:
                flash(f'Error processing face data: {str(e)}. Employee added without face registration.', 'warning')
        
        db.session.add(employee)
        db.session.commit()
        
        # Reload face system if face was registered
        if face_data and employee.face_encoding:
            init_face_system()
        
        flash('Employee added successfully!', 'success')
        return redirect(url_for('employees'))
    
    return render_template('add_employee.html')

@app.route('/update_employee/<employee_id>', methods=['GET', 'POST'])
def update_employee(employee_id):
    employee = Employee.query.filter_by(employee_id=employee_id).first_or_404()
    
    if request.method == 'POST':
        employee.name = request.form['name']
        employee.department = request.form['department']
        employee.email = request.form.get('email')
        employee.phone = request.form.get('phone')
        
        db.session.commit()
        flash('Employee updated successfully!', 'success')
        return redirect(url_for('employees'))
    
    return render_template('update_employee.html', employee=employee)

@app.route('/delete_employee/<employee_id>')
def delete_employee(employee_id):
    employee = Employee.query.filter_by(employee_id=employee_id).first_or_404()
    employee.is_active = False
    db.session.commit()
    flash('Employee deleted successfully!', 'success')
    return redirect(url_for('employees'))

@app.route('/attendance')
def attendance():
    return render_template('attendance.html')

@app.route('/check_in', methods=['POST'])
def check_in():
    data = request.json
    employee_id = data.get('employee_id')
    
    if not employee_id:
        return jsonify({'success': False, 'message': 'Employee ID required'})
    
    employee = Employee.query.filter_by(employee_id=employee_id).first()
    if not employee:
        return jsonify({'success': False, 'message': 'Employee not found'})
    
    today = date.today()
    existing_attendance = Attendance.query.filter_by(employee_id=employee_id, date=today).first()
    
    if existing_attendance and existing_attendance.check_in:
        return jsonify({'success': False, 'message': 'Already checked in today'})
    
    attendance = Attendance(
        employee_id=employee_id,
        check_in=datetime.datetime.now(),
        date=today
    )
    
    db.session.add(attendance)
    db.session.commit()
    
    return jsonify({'success': True, 'message': f'Checked in successfully at {attendance.check_in.strftime("%H:%M:%S")}'})

@app.route('/check_out', methods=['POST'])
def check_out():
    data = request.json
    employee_id = data.get('employee_id')
    
    if not employee_id:
        return jsonify({'success': False, 'message': 'Employee ID required'})
    
    today = date.today()
    attendance = Attendance.query.filter_by(employee_id=employee_id, date=today).first()
    
    if not attendance or not attendance.check_in:
        return jsonify({'success': False, 'message': 'No check-in record found'})
    
    if attendance.check_out:
        return jsonify({'success': False, 'message': 'Already checked out today'})
    
    check_out_time = datetime.datetime.now()
    attendance.check_out = check_out_time
    
    # Calculate hours worked
    time_diff = check_out_time - attendance.check_in
    attendance.hours_worked = time_diff.total_seconds() / 3600
    
    # Determine status
    if attendance.check_in.hour > 9:
        attendance.status = 'Late'
    elif attendance.hours_worked < 4:
        attendance.status = 'Half Day'
    else:
        attendance.status = 'Present'
    
    db.session.commit()
    
    return jsonify({'success': True, 'message': f'Checked out successfully at {check_out_time.strftime("%H:%M:%S")}'})

@app.route('/face_recognition', methods=['POST'])
def face_recognition():
    data = request.json
    image_data = data.get('image')
    
    if not image_data:
        return jsonify({'success': False, 'message': 'No image data'})
    
    # Decode base64 image
    image_data = image_data.split(',')[1]
    image_bytes = base64.b64decode(image_data)
    image = Image.open(BytesIO(image_bytes))
    frame = np.array(image)
    
    # Recognize face
    global face_system
    if not face_system:
        return jsonify({'success': False, 'message': 'Face recognition system not initialized'})
    
    employee_id, confidence, face_locations = face_system.recognize_face(frame)
    
    if employee_id:
        employee = Employee.query.filter_by(employee_id=employee_id).first()
        if employee:
            return jsonify({
                'success': True,
                'employee_id': employee_id,
                'name': employee.name,
                'confidence': confidence
            })
    
    return jsonify({'success': False, 'message': 'Face not recognized'})

@app.route('/register_face', methods=['POST'])
def register_face():
    data = request.json
    employee_id = data.get('employee_id')
    image_data = data.get('image')
    
    if not employee_id or not image_data:
        return jsonify({'success': False, 'message': 'Employee ID and image required'})
    
    employee = Employee.query.filter_by(employee_id=employee_id).first()
    if not employee:
        return jsonify({'success': False, 'message': 'Employee not found'})
    
    # Decode and process image
    image_data = image_data.split(',')[1]
    image_bytes = base64.b64decode(image_data)
    image = Image.open(BytesIO(image_bytes))
    frame = np.array(image)
    
    # Extract face encoding
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    face_locations = face_recognition.face_locations(rgb_frame)
    
    if len(face_locations) == 0:
        return jsonify({'success': False, 'message': 'No face detected in image'})
    
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
    if len(face_encodings) == 0:
        return jsonify({'success': False, 'message': 'Could not extract face features'})
    
    # Store face encoding
    face_encoding = face_encodings[0].tolist()
    employee.face_encoding = json.dumps(face_encoding)
    db.session.commit()
    
    # Reload face system
    global face_system
    init_face_system()
    
    return jsonify({'success': True, 'message': 'Face registered successfully'})

@app.route('/employee_directory')
def employee_directory():
    employees = Employee.query.filter_by(is_active=True).all()
    return render_template('employee_directory.html', employees=employees)

@app.route('/reports')
def reports():
    selected_date = request.args.get('date', date.today().strftime('%Y-%m-%d'))
    
    try:
        report_date = datetime.datetime.strptime(selected_date, '%Y-%m-%d').date()
    except:
        report_date = date.today()
    
    # Get attendance records for the selected date
    attendance_records = db.session.query(
        Attendance.employee_id,
        Employee.name,
        Employee.department,
        Attendance.check_in,
        Attendance.check_out,
        Attendance.hours_worked,
        Attendance.status
    ).join(Employee, Attendance.employee_id == Employee.employee_id)\
     .filter(Attendance.date == report_date)\
     .order_by(Attendance.check_in).all()
    
    return render_template('reports.html', 
                         records=attendance_records,
                         selected_date=selected_date)

@app.route('/export_reports')
def export_reports():
    selected_date = request.args.get('date', date.today().strftime('%Y-%m-%d'))
    
    try:
        report_date = datetime.datetime.strptime(selected_date, '%Y-%m-%d').date()
    except:
        report_date = date.today()
    
    # Get attendance records
    attendance_records = db.session.query(
        Attendance.employee_id,
        Employee.name,
        Employee.department,
        Attendance.check_in,
        Attendance.check_out,
        Attendance.hours_worked,
        Attendance.status
    ).join(Employee, Attendance.employee_id == Employee.employee_id)\
     .filter(Attendance.date == report_date)\
     .order_by(Attendance.check_in).all()
    
    # Create CSV
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Employee ID', 'Name', 'Department', 'Check In', 'Check Out', 'Hours Worked', 'Status'])
    
    for record in attendance_records:
        check_in = record.check_in.strftime('%H:%M:%S') if record.check_in else ''
        check_out = record.check_out.strftime('%H:%M:%S') if record.check_out else ''
        hours = f"{record.hours_worked:.2f}" if record.hours_worked else ''
        
        writer.writerow([
            record.employee_id,
            record.name,
            record.department,
            check_in,
            check_out,
            hours,
            record.status
        ])
    
    output.seek(0)
    
    # Create response
    mem = io.BytesIO()
    mem.write(output.getvalue().encode('utf-8'))
    mem.seek(0)
    
    return send_file(
        mem,
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'attendance_report_{selected_date}.csv'
    )

# API Endpoints
@app.route('/api/system_stats')
def api_system_stats():
    total_employees = Employee.query.filter_by(is_active=True).count()
    today = date.today()
    present_today = db.session.query(Attendance.employee_id).filter_by(date=today).distinct().count()
    
    return jsonify({
        'total_employees': total_employees,
        'present_today': present_today
    })

@app.route('/api/today_attendance')
def api_today_attendance():
    today = date.today()
    
    attendance_records = db.session.query(
        Attendance.employee_id,
        Employee.name,
        Attendance.check_in,
        Attendance.check_out,
        Attendance.hours_worked,
        Attendance.status
    ).join(Employee, Attendance.employee_id == Employee.employee_id)\
     .filter(Attendance.date == today)\
     .order_by(Attendance.check_in).all()
    
    result = []
    for record in attendance_records:
        result.append({
            'employee_id': record.employee_id,
            'name': record.name,
            'check_in': record.check_in.isoformat() if record.check_in else None,
            'check_out': record.check_out.isoformat() if record.check_out else None,
            'hours_worked': record.hours_worked,
            'status': record.status
        })
    
    return jsonify(result)

@app.route('/api/recent_activity')
def api_recent_activity():
    today = date.today()
    
    # Get recent check-ins and check-outs from today
    recent_activities = []
    
    # Get check-ins
    check_ins = db.session.query(
        Attendance.employee_id,
        Employee.name,
        Attendance.check_in
    ).join(Employee, Attendance.employee_id == Employee.employee_id)\
     .filter(Attendance.date == today)\
     .filter(Attendance.check_in.isnot(None))\
     .order_by(Attendance.check_in.desc())\
     .limit(10).all()
    
    for check_in in check_ins:
        recent_activities.append({
            'employee_id': check_in.employee_id,
            'name': check_in.name,
            'time': check_in.check_in.isoformat(),
            'type': 'check_in'
        })
    
    # Get check-outs
    check_outs = db.session.query(
        Attendance.employee_id,
        Employee.name,
        Attendance.check_out
    ).join(Employee, Attendance.employee_id == Employee.employee_id)\
     .filter(Attendance.date == today)\
     .filter(Attendance.check_out.isnot(None))\
     .order_by(Attendance.check_out.desc())\
     .limit(10).all()
    
    for check_out in check_outs:
        recent_activities.append({
            'employee_id': check_out.employee_id,
            'name': check_out.name,
            'time': check_out.check_out.isoformat(),
            'type': 'check_out'
        })
    
    # Sort by time and return latest 10
    recent_activities.sort(key=lambda x: x['time'], reverse=True)
    
    return jsonify(recent_activities[:10])

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
