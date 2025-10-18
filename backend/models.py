# Database models and schema definitions of the project.

from datetime import datetime, timedelta
from .extensions import db

# Association: doctor - department (one doctor - one department)
class Department(db.Model):
    __tablename__ = 'departments'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    description = db.Column(db.String(255))

    doctors = db.relationship('Doctor', backref='department', lazy=True)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "description": self.description}

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'admin', 'doctor', 'patient'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # relationship: if doctor - link in Doctor table, if patient -link in Patient table
    doctor = db.relationship('Doctor', back_populates='user', uselist=False)
    patient = db.relationship('Patient', back_populates='user', uselist=False)

    def set_password(self, hashfunc):
        self.password_hash = hashfunc

    def to_dict(self):
        return {"id": self.id, "username": self.username, "email": self.email, "role": self.role}

# Doctor profile and details
class Doctor(db.Model):
    __tablename__ = 'doctors'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    specialization = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=True)
    is_active = db.Column(db.Boolean, default=True)  # blacklisting flag for doctors

    user = db.relationship('User', back_populates='doctor')
    appointments = db.relationship('Appointment', back_populates='doctor', lazy=True)
    availabilities = db.relationship('Availability', back_populates='doctor', lazy=True)

    def to_dict(self):
        return {
            "id": self.id, "user_id": self.user_id, "name": self.name,
            "specialization": self.specialization, "phone": self.phone,
            "email": self.email, "department_id": self.department_id,
            "is_active": self.is_active
        }

class Patient(db.Model):
    __tablename__ = 'patients'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    dob = db.Column(db.Date)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    address = db.Column(db.String(255))
    is_active = db.Column(db.Boolean, default=True)

    user = db.relationship('User', back_populates='patient')
    appointments = db.relationship('Appointment', back_populates='patient', lazy=True)
    treatments = db.relationship('Treatment', back_populates='patient', lazy=True)

    def to_dict(self):
        return {
            "id": self.id, "user_id": self.user_id, "name": self.name,
            "dob": self.dob.isoformat() if self.dob else None, "phone": self.phone,
            "email": self.email, "address": self.address, "is_active": self.is_active
        }

class Appointment(db.Model):
    __tablename__ = 'appointments'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    scheduled_at = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), default='booked')  # booked /completed /cancelled /no-show
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text)

    patient = db.relationship('Patient', back_populates='appointments')
    doctor = db.relationship('Doctor', back_populates='appointments')
    treatment = db.relationship('Treatment', back_populates='appointment', uselist=False)

    def to_dict(self):
        return {
            "id": self.id, "patient_id": self.patient_id, "doctor_id": self.doctor_id,
            "scheduled_at": self.scheduled_at.isoformat(), "status": self.status,
            "notes": self.notes
        }

class Treatment(db.Model):
    __tablename__ = 'treatments'
    id = db.Column(db.Integer, primary_key=True)
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointments.id'), nullable=False)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    diagnosis = db.Column(db.Text)
    prescriptions = db.Column(db.Text)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    appointment = db.relationship('Appointment', back_populates='treatment')
    patient = db.relationship('Patient', back_populates='treatments')

    def to_dict(self):
        return {
            "id": self.id, "appointment_id": self.appointment_id, "patient_id": self.patient_id,
            "doctor_id": self.doctor_id, "diagnosis": self.diagnosis, "prescriptions": self.prescriptions,
            "notes": self.notes, "created_at": self.created_at.isoformat()
        }

# Availability slots for doctors when they can take appointments
class Availability(db.Model):
    __tablename__ = 'availabilities'
    id = db.Column(db.Integer, primary_key=True)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    start = db.Column(db.DateTime, nullable=False)
    end = db.Column(db.DateTime, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    doctor = db.relationship('Doctor', back_populates='availabilities')

    def to_dict(self):
        return {"id": self.id, "doctor_id": self.doctor_id, "start": self.start.isoformat(), "end": self.end.isoformat()}







# from datetime import datetime
# from werkzeug.security import generate_password_hash, check_password_hash
# from flask_login import UserMixin
# from werkzeug.security import generate_password_hash, check_password_has
# from extensions import db, login_manager
# class User(db.Model, UserMixin):
# 	__tablename__ = 'users'
# 	id = db.Column(db.Integer, primary_key=True)
# 	username = db.Column(db.String(80), unique=True, nullable=False)
# 	email = db.Column(db.String(120), unique=True, nullable=False)
# 	password_hash = db.Column(db.String(200), nullable=False)
# 	role = db.Column(db.String(20), nullable=False, default='patient')
# 	created_at = db.Column(db.DateTime, default=datetime.utcnow)
# 	def set_password(self, password):
# 	self.password_hash = generate_password_hash(password)
# 	def check_password(self, password):
# 	return check_password_hash(self.password_hash, password)
# class Patient(db.Model):
# 	id = db.Column(db.Integer, primary_key=True)
# 	name = db.Column(db.String(120), nullable=False)
# 	dob = db.Column(db.String(20))
# 	phone = db.Column(db.String(20))
# 	email = db.Column(db.String(120))
# 	address = db.Column(db.String(255))
# 	created_at = db.Column(db.DateTime, default=datetime.utcnow)
# 	def to_dict(self):
# return {
# 			'id': self.id,
# 'name': self.name,
# 'dob': self.dob,
# 			'phone': self.phone,
# 	'email': self.email,
# 		'address': self.address,
# 		'created_at': self.created_at.isoformat() if self.created_at else None
# 	}
# class Doctor(db.Model):
# id = db.Column(db.Integer, primary_key=True)
# name = db.Column(db.String(120), nullable=False)
# specialization = db.Column(db.String(120))
# phone = db.Column(db.String(20))
# email = db.Column(db.String(120))

# 	def to_dict(self):
# 	return {
# 	'id': self.id,
# 	'name': self.name,
# 	'specialization': self.specialization,
# 	'phone': self.phone,
# 	'email': self.email
# }
# class Appointment(db.Model):
# id = db.Column(db.Integer, primary_key=True)
# patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
# doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id'), nullable=False)
# scheduled_at = db.Column(db.DateTime, nullable=False)
# status = db.Column(db.String(32), default='scheduled')
# notes = db.Column(db.Text)
# patient = db.relationship('Patient', backref=db.backref('appointments', lazy=True))
# doctor = db.relationship('Doctor', backref=db.backref('appointments', lazy=True))
#def to_dict(self):
# return {
# 'id': self.id,
# 'patient_id': self.patient_id,
# 'doctor_id': self.doctor_id,
# 'scheduled_at': self.scheduled_at.isoformat() if self.scheduled_at else None,
# 'status': self.status,
# 'notes': self.notes
# }
# @login_manager.user_loader
# def load_user(user_id):
# return User.query.get(int(user_id))
