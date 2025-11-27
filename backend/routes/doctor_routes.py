
# This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.
#============================================================-----------------------------
# Doctor endpoints — view assigned appointments, complete appointment, add availability
#============================================================-----------------------------
from flask import Blueprint, request, jsonify
from extensions import db
from models import User, Doctor, Patient, Appointment, Treatment
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

doctor_routes = Blueprint('doctor', __name__)
# this is for get current log in doctor
def getCurrentDoctor():
    user_id = get_jwt_identity()
    # tokens store subject as string; convert to int if possible for DB lookup
    try:
        if isinstance(user_id, str) and user_id.isdigit():
            user_id = int(user_id)
    except Exception:
        pass
    user = User.query.get(user_id)
    if not user or user.role != 'doctor':
        return None
    return Doctor.query.filter_by(user_id=user.id).first()

# this is for Doctor dashbaord stat
@doctor_routes.route('/dashboard')
@jwt_required()
def doctordashboard():
    doctor = getCurrentDoctor()
    if not doctor:
        return jsonify({'error': 'Doctor access required'}), 403
# this is for Gather stat
    stats = {
        'total_appointments': Appointment.query.filter_by(doctor_id=doctor.id).count(),
        'today_appointments': Appointment.query.filter(
            Appointment.doctor_id == doctor.id,
            db.func.date(Appointment.appointment_date) == db.func.date('now')
        ).count(),
        'pending_treatments': Treatment.query.filter_by(doctor_id=doctor.id).count()
    }

    return jsonify(stats), 200


# this is for Get all apointment asigned a doctor
@doctor_routes.route('/appointments')
@jwt_required()
def getDoctorAppointments():
    doctor = getCurrentDoctor()
    if not doctor:
        return jsonify({'error': 'Doctor access required'}), 403

    appointments = Appointment.query.filter_by(doctor_id=doctor.id).all()
    return jsonify([appointment.to_dict() for appointment in appointments]), 200


# this is for Update apointment stats
@doctor_routes.route('/appointments/<int:appointment_id>', methods=['PUT'])
@jwt_required()
def updateAppointmentStatus(appointment_id):
    doctor = getCurrentDoctor()
    if not doctor:
        return jsonify({'error': 'Doctor access required'}), 403

    appointment = Appointment.query.filter_by(id=appointment_id, doctor_id=doctor.id).first()
    if not appointment:
        return jsonify({'error': 'Appointment not found'}), 404

    data = request.get_json()
    if 'status' in data:
        appointment.status = data['status']
    if 'notes' in data:
        appointment.notes = data['notes']

    db.session.commit()
    return jsonify({'message': 'Appointment updated', 'appointment': appointment.to_dict()}), 200

# this is for Create treatment recordings
@doctor_routes.route('/treatments', methods=['POST'])
@jwt_required()
def createTreatment():
    doctor = getCurrentDoctor()
    if not doctor:
        return jsonify({'error': 'Doctor access required'}), 403

    try:
        data = request.get_json()

        # Handleing followingup date - it mightt be None to empty
        follow_up_date = None
        if data.get('follow_up_date'):
            try:
                follow_up_date = datetime.fromisoformat(data['follow_up_date'].replace('Z', '+00:00'))
            except ValueError:
                return jsonify({'error': 'Invalid follow-up date format'}), 400

        treatment = Treatment(
            patient_id=data['patient_id'],
            doctor_id=doctor.id,
            appointment_id=data.get('appointment_id'),
            diagnosis=data['diagnosis'],
            prescription=data.get('prescription', ''),
            treatment_notes=data.get('treatment_notes', ''),
            follow_up_date=follow_up_date
        )

        db.session.add(treatment)
        db.session.commit()

        return jsonify({'message': 'Treatment record created', 'treatment': treatment.to_dict()}), 201
# this is for Error handeling
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
    

# this is for Get all treatmentt recordings of any doctor
@doctor_routes.route('/treatments')
@jwt_required()
def getdoctortreatments():
    doctor = getCurrentDoctor()
    if not doctor:
        return jsonify({'error': 'Doctor access required'}), 403

    treatments = Treatment.query.filter_by(doctor_id=doctor.id).all()
    return jsonify([treatment.to_dict() for treatment in treatments]), 200
# this is for Update doctor avalablity stats


@doctor_routes.route('/availability', methods=['PUT'])
@jwt_required()
def updateAvailability():
    doctor = getCurrentDoctor()
    if not doctor:
        return jsonify({'error': 'Doctor access required'}), 403
# this is for Get data from requesting
    data = request.get_json()
    if 'is_available' in data:
        doctor.is_available = data['is_available']
        db.session.commit()
        return jsonify({
            'message': 'Availability updated',
            'is_available': doctor.is_available
        }), 200
    
    return jsonify({'error': 'No availability data provided'}), 400







#---------------------------------------------------------------------------------------------------
#===========================================================================================================

# from flask import Blueprint, jsonify, request
# from fask_login import login_required, current_user
# from ..models iport Appointment, Treatment
# from ..extensions import db
# docto_bp = Blueprint("doctor", __name__)
# def doctor_reuired():
#     return current_user.is_authenticated and current_user.role == "doctor"
# @doctor_bp.route("/dahboard", methods=["GET"])
# @login_required
# def doctor_dashboard():
#     if not doctor_required():
#         return jsonify({"error": "Unauthorized"}), 403
#     appointents = Appointment.query.filter_by(doctor_id=current_user.id).all()
#     data = [
#         
#             "id": appt.id,
#             "patient_id": appt.patient_id,
#             "status": appt.status,
#             "date": str(appt.date)
#         } fr appt in appointments
#     ]
#     return jsonify({"appointments": data}), 20
# @doctor_bp.route("/update_ppointment/<int:appointment_id>", methods=["PUT"])
# @login_required
# def updateappointment(appointment_id):
#     if not doctor_required():
#      return jsoify({"error": "Unauthorized"}), 403
#     appt = Appointment.query.get(appointment_id)
#     if not appt:
#     return jsonify({"error": "Appointment not found"}), 404
#     data = request.json
#     appt.status =data.get("status", appt.status)
#     db.ession.commit()
#     return jsonify({"message": "Appointment updated"}), 200
# @doctor_bproute("/add_treatment", methods=["POST"])
# @loginrequired
# def add_tratment():
#     if not doctor_required():
#         returnjsonify({"error": "Unauthorized"}), 403
#     data = request.json
#     treatmen = Treatment(
#         appointent_id=data["appointment_id"],
#         description=dat["description"],
#         prescription=data["prescription"]
#     db.session.add(treatment)
#     db.sesion.commit()
#     return jsonif({"message": "Treatment added"}), 201
