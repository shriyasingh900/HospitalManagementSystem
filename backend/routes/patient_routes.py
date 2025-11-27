
# // This is the blueprint for what a patient looks like in the db. defines all the fields i need to store
# // to makes sure i dont save invalid data, sets the rules for required fields
# Patient endpoints---= view profile, book appointment, view history
# ============================================================

from flask import Blueprint, request, jsonify
from extensions import db
from models import User, Patient, Appointment, Treatment, Doctor
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

patient_routes = Blueprint('patient', __name__)
# this is for Get current pateint helper functions
def getCurrentPatient():
    user_id = get_jwt_identity()
    # tokens store subject as string; convert to int if possible for DB lookup
    try:
        if isinstance(user_id, str) and user_id.isdigit():
            user_id = int(user_id)
    except Exception:
        pass
    user = User.query.get(user_id)
    if not user or user.role != 'patient':
        return None
    return Patient.query.filter_by(user_id=user.id).first()



# this is for Pateint dashbaord stat
@patient_routes.route('/dashboard')
@jwt_required()
def patientDashboard():
    patient = getCurrentPatient()
    if not patient:
        return jsonify({'error': 'Patient access required'}), 403
    # this is for Get pateint stat
    stats = {
        'total_appointments': Appointment.query.filter_by(patient_id=patient.id).count(),
        'upcoming_appointments': Appointment.query.filter(
            Appointment.patient_id == patient.id,
            Appointment.appointment_date >= datetime.utcnow(),
            Appointment.status == 'scheduled'
        ).count(),
        'treatment_history': Treatment.query.filter_by(patient_id=patient.id).count()
    }
    
    return jsonify(stats), 200

# this is for Manageing apointments route
@patient_routes.route('/appointments', methods=['GET', 'POST'])
@jwt_required()
def manageAppointments():
    patient = getCurrentPatient()
    if not patient:
        return jsonify({'error': 'Patient access required'}), 403
    
    if request.method == 'GET':
        appointments = Appointment.query.filter_by(patient_id=patient.id).all()
        return jsonify([appointment.to_dict() for appointment in appointments]), 200
    
    elif request.method == 'POST':
        try:
            data = request.get_json()
            
            # Handleing date's parsing safe
            appointment_date = None
            if data.get('appointment_date'):
                try:
                    appointment_date = datetime.fromisoformat(data['appointment_date'].replace('Z', '+00:00'))
                except ValueError:
                    return jsonify({'error': 'Invalid appointment date format'}), 400
            # this is for Create new apointmentss
            appointment = Appointment(
                patient_id=patient.id,
                doctor_id=data['doctor_id'],
                appointment_date=appointment_date,
                reason=data.get('reason', ''),
                status='scheduled'
            )
            
            db.session.add(appointment)
            db.session.commit()
            
            return jsonify({'message': 'Appointment booked', 'appointment': appointment.to_dict()}), 201
        
        except Exception as e:
            db.session.rollback()
            return jsonify({'error': str(e)}), 500
        

# this is for Updateing and deleting apointment route
@patient_routes.route('/appointments/<int:appointment_id>', methods=['PUT', 'DELETE'])
@jwt_required()
def manageAppointment(appointment_id):
    patient = getCurrentPatient()
    if not patient:
        return jsonify({'error': 'Patient access required'}), 403
    # this is for Fetch apointment by a ids
    appointment = Appointment.query.filter_by(id=appointment_id, patient_id=patient.id).first()
    if not appointment:
        return jsonify({'error': 'Appointment not found'}), 404
    # this is for Updateing a apointment
    if request.method == 'PUT':
        data = request.get_json()
        if 'status' in data:
            appointment.status = data['status']
        if 'reason' in data:
            appointment.reason = data['reason']
        # this is for Handleing date's parsing safe
        db.session.commit()
        return jsonify({'message': 'Appointment updated', 'appointment': appointment.to_dict()}), 200
    
    elif request.method == 'DELETE':
        db.session.delete(appointment)
        db.session.commit()
        return jsonify({'message': 'Appointment cancelled'}), 200
    

# this is for Getting pateint treatment history
@patient_routes.route('/treatments')
@jwt_required()
def getpatientTreatments():
    patient = getCurrentPatient()
    if not patient:
        return jsonify({'error': 'Patient access required'}), 403
    
    treatments = Treatment.query.filter_by(patient_id=patient.id).all()
    return jsonify([treatment.to_dict() for treatment in treatments]), 200

# this is for Getting avalable doctor
@patient_routes.route('/doctors')
@jwt_required()
def getavailabledoctors():
    patient = getCurrentPatient()
    if not patient:
        return jsonify({'error': 'Patient access required'}), 403
    
    doctors = Doctor.query.filter_by(is_available=True).all()
    return jsonify([doctor.to_dict() for doctor in doctors]), 200




# This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.

#-----------------------------------------------------------------------------------------------------
#----------========================================================-----------------================
# from flask import Blueprint, jsonify, request
# from flask_login import login_required, current_user
# from ..models import User, Aointment
# from ..extensions import 
# patient_b = Blueprint("patient", __name__)
# def patient_required():
#     return current_user.is_authenticated and current_user.role == "patient"
# @patient_bp.route("/profile", methods=["GET"])
# @login_required
# def profile(
#  if not patient_required():
#  return jsoniy({"error": "Unauthorized"}), 403
#   return jsonify({
#   "name": current_user.name,
#      "email": current_user.email,
#  }), 2
# @patient_bp.route("/update_profile", methods=["PUT"])
# @login_required
# def update_profile():
#  if not patient_required():
#  return jsonify({"error": "Unauthorized"}), 403
# da = request.json
#  current_user.name = data.get("name", current_user.name)
#   db.session.commit()
#  return jsonify({"message": "Profile updated successfully"}), 200
# @patient_bp.route("/book_appointment", methods=["POST"])
# @login_required
# def book_appointment():
#  f not patient_required():
#    return jsonify({"error": "Unauthorized"}), 403
#  ata = request.json
#  appt = Appointment(
#      doctor_id=data["doctor_id"],
#    paent_id=current_user.id,
#    date=data["date"],
#      status="Booked"
# db.session.add(appt)
#     db.session.commit()
# return jsonify({"message": "Appointment booked"}), 201
