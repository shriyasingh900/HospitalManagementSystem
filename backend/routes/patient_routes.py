
# Patient endpoints---= view profile, book appointment, view history

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from ..models import Patient, Doctor, Appointment, Availability
from ..extensions import db
from ..utils import role_required
from datetime import datetime

patient_bp = Blueprint("patient_bp", __name__)
@patient_bp.route("/profile", methods=["GET"])
@login_required
@role_required("patient")
def profile():
    p = Patient.query.filter_by(user_id=current_user.id).first()
    if not p:
        return jsonify({"msg": "Patient profile missing"}), 404
    return jsonify({"patient": p.to_dict()})

@patient_bp.route("/doctors", methods=["GET"])
@login_required
@role_required("patient")
def list_doctors():
    q = request.args.get("q", "")
    docs = Doctor.query.filter((Doctor.full_name.ilike(f"%{q}%")) | (Doctor.specialization.ilike(f"%{q}%"))).all()
    return jsonify([d.to_dict() for d in docs])

@patient_bp.route("/appointments", methods=["POST"])
@login_required
@role_required("patient")
def book_appointment():
    data = request.get_json() or {}
    doctor_id = data.get("doctor_id")
    scheduled_at = data.get("scheduled_at")
    if not doctor_id or not scheduled_at:
        return jsonify({"msg": "doctor_id and scheduled_at required"}), 400

    scheduled_dt = datetime.fromisoformat(scheduled_at)
    # checking availability
    avail = Availability.query.filter(Availability.doctor_id==doctor_id, Availability.start <= scheduled_dt, Availability.end > scheduled_dt).first()
    if not avail:
        return jsonify({"msg": "Doctor not available at that time"}), 400

    # conflict checking
    conflict = Appointment.query.filter(Appointment.doctor_id==doctor_id, Appointment.scheduled_at==scheduled_dt, Appointment.status!='cancelled').first()
    if conflict:
        return jsonify({"msg": "Time slot already booked"}), 400

    # patient profile
    patient = Patient.query.filter_by(user_id=current_user.id).first()
    appt = Appointment(patient_id=patient.id, doctor_id=doctor_id, scheduled_at=scheduled_dt, notes=data.get("notes"))
    db.session.add(appt)
    db.session.commit()
    return jsonify({"msg": "Appointment booked", "appointment": appt.to_dict()}), 201

@patient_bp.route("/appointments", methods=["GET"])
@login_required
@role_required("patient")
def my_appointments():
    patient = Patient.query.filter_by(user_id=current_user.id).first()
    appts = Appointment.query.filter_by(patient_id=patient.id).order_by(Appointment.scheduled_at.desc()).all()
    return jsonify([a.to_dict() for a in appts])




#-----------------------------------------------------------------------------------------------------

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
