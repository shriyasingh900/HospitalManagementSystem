# ================================-------------============================
# this is to Database models and schema definitions of the project.
# ========================================================-------------====

from extensions import db, bcrypt
from datetime import datetime
from flask_bcrypt import generate_password_hash, check_password_hash

# ======------============== USERs MODEL =======-------=============
# this is to User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # admin, doctor, pateint
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # this is for set password using hashing
    def set_password(self, password):
        self.password_hash = generate_password_hash(password).decode('utf-8')

    # this is for verify hash password
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    # this is for convert user object to dictonary
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


# =========-----=========== DOCTORs MODEL ====________================
# this is to Doctors models
class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    license_number = db.Column(db.String(50), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    is_available = db.Column(db.Boolean, default=True)
    user = db.relationship('User', backref=db.backref('doctor', uselist=False))

    # this is for convert doctor object to dictonary
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'specialization': self.specialization,
            'license_number': self.license_number,
            'phone': self.phone,
            'address': self.address,
            'is_available': self.is_available,
            'user': self.user.to_dict() if self.user else None
        }


# =========+++++=========== PATIENT MODEL ========+++++============
# this is to Pateint models
class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    emergency_contact = db.Column(db.String(100))
    blood_type = db.Column(db.String(5))
    user = db.relationship('User', backref=db.backref('patient', uselist=False))

    # this is for convert pateint object to dictonary
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'date_of_birth': self.date_of_birth.isoformat() if self.date_of_birth else None,
            'gender': self.gender,
            'phone': self.phone,
            'address': self.address,
            'emergency_contact': self.emergency_contact,
            'blood_type': self.blood_type,
            'user': self.user.to_dict() if self.user else None
        }

# ========-------============ APOINTMENT MODELs =======----------=============
# this is to Apointment models
class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id'), nullable=False)
    appointment_date = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), default='scheduled')  # schduled, completed, canceled
    reason = db.Column(db.Text)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    patient = db.relationship('Patient', backref=db.backref('appointments', lazy=True))
    doctor = db.relationship('Doctor', backref=db.backref('appointments', lazy=True))

    # this is for convert apointment object to dictonary
    def to_dict(self):
        return {
            'id': self.id,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'appointment_date': self.appointment_date.isoformat(),
            'status': self.status,
            'reason': self.reason,
            'notes': self.notes,
            'created_at': self.created_at.isoformat(),
            'patient': self.patient.to_dict() if self.patient else None,
            'doctor': self.doctor.to_dict() if self.doctor else None
        }


# =========+++++++++++=========== TREATMENT MODEL =====------+++===============
# this is to Treatment model
class Treatment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id'), nullable=False)
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointment.id'), nullable=True)
    diagnosis = db.Column(db.Text, nullable=False)
    prescription = db.Column(db.Text)
    treatment_notes = db.Column(db.Text)
    treatment_date = db.Column(db.DateTime, default=datetime.utcnow)
    follow_up_date = db.Column(db.DateTime, nullable=True)
    
    patient = db.relationship('Patient', backref=db.backref('treatments', lazy=True))
    doctor = db.relationship('Doctor', backref=db.backref('treatments', lazy=True))
    appointment = db.relationship('Appointment', backref=db.backref('treatment', uselist=False))

    # this is for convert treatment object to dictonary
    def to_dict(self):
        return {
            'id': self.id,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'appointment_id': self.appointment_id,
            'diagnosis': self.diagnosis,
            'prescription': self.prescription,
            'treatment_notes': self.treatment_notes,
            'treatment_date': self.treatment_date.isoformat(),
            'follow_up_date': self.follow_up_date.isoformat() if self.follow_up_date else None,
            'patient': self.patient.to_dict() if self.patient else None,
            'doctor': self.doctor.to_dict() if self.doctor else None
        }





# This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.



#---------------------------------------------------------------------------
# // The main screen you see after you log in successfully to shows a quick overview, like todays appointments count
# // Has some quick links to other parts of the application

#-----------------++++++++++++++====================================================================
# from datetime import datetime
# from werkzeug.security import generate_password_hash, check_password_hash
# from flask_login import UserMixin
# from werkzeug.security mport generate_password_hash, check_password_has
# from extension import db, login_manager
# class User(db.Model, UserMixin):
# 	__tablename__ = 'users'
# 	id = db.Column(db.Integer, primary_key=True)
# 	username = dbColumn(db.String(80), unique=True, nullable=False)
# 	email = db.Column(db.String(120), unique=True, nullable=False)
# 	password_hash = db.Column(db.String(200), nullable=False)
# 	role = db.Column(db.String(20), nullable=False, default='patient')
# 	created_at = db.Column(db.DateTime, default=datetime.utcnow)
# 	def set_password(self, password):
# 	self.password_hash = generate_password_hash(password)
# 	def check_password(self, password):
# 	return check_password_ash(self.password_hash, password)
# class Patient(db.Model):
# 	id = db.Column(db.Integer, primary_key=True)
# 	name = db.Column(db.String(120), nullable=False)
# 	dob = db.Column(db.String(20))
# 	phone = db.Colum(db.String(20))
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
# id = dbColumn(db.Integer, primary_key=True)
# name = db.Column(db.String(120), nullable=False)
# specialization =db.Column(db.String(120))
# phone = db.Column(db.String(20))
# email = db.Column(db.String(120))
# 	def to_dict(self):
# 	return {
# 	'id': self.id,
# 	'nam': self.name,
# 	'speciaization': self.specialization,
# 	'phone': self.phone,
# 	'email': self.

# class Appointment(db.Model):
# id = db.Column(db.Integer, primary_key=True)
# patient_id = db.Clumn(db.Integer, db.ForeignKey('patient.id'), nullable=False)
# doctor_id = db.Column(db.Integer, dbForeignKey('doctor.id'), nullable=False)
# scheduled_at = db.Column(db.DateTime, nullable=False)
# status= db.Column(db.String(32), defaut='scheduled')
# notes =db.(db.Text)
# patient = db.relationship('Patient', bakref=db.backref('appointments', lazy=True))
# doctor = db.reationship('Doctor', backref=db.backref('appointments', lazy=True))
#def to_dict(self):
# return {
# 'id': self.id,
# 'patint_id': slf.patient_id,
# 'doctor_id': self.doctor_id,
# 'scheduled_at': self.sceduled_at.isoformat() if self.scheduled_at else None,
# 'status' self.status,
# 'notes': self.notes
# @login_maager.user_loader
# def load_user(user_id):
# return User.query.get(int(user_id))
