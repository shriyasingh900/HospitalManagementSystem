
# Doctor endpoints----= view assigned appointments, complete appointment, add availability

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from ..models import User, Doctor, Appointment, Treatment, Availability, Patient
from ..extensions import db
from ..utils import role_required
from datetime import datetime

doctor_bp = Blueprint("doctor_bp", __name__)
@doctor_bp.route("/dashboard", methods=["GET"])
@login_required
@role_required("doctor")
def dashboard():
    # Returrn thr next 7 days appointments for logged in doctor
    doc = Doctor.query.filter_by(user_id=current_user.id).first()
    if not doc:
        return jsonify({"msg": "Doctor profile not found"}), 404
    now = datetime.utcnow()
    future = now  # the window filtering here
    appts = Appointment.query.filter_by(doctor_id=doc.id).order_by(Appointment.scheduled_at).all()
    return jsonify([a.to_dict() for a in appts])

@doctor_bp.route("/appointments/<int:aid>/complete", methods=["POST"])
@login_required
@role_required("doctor")
def complete_appointment(aid):
    doc = Doctor.query.filter_by(user_id=current_user.id).first()
    appt = Appointment.query.get_or_404(aid)
    if appt.doctor_id != doc.id:
        return jsonify({"msg": "Not your appointment"}), 403
    appt.status = "completed"
    data = request.get_json() or {}
    treat = Treatment(appointment_id=appt.id, patient_id=appt.patient_id, doctor_id=doc.id,
                      diagnosis=data.get("diagnosis"), prescriptions=data.get("prescriptions"))
    db.session.add(treat)
    db.session.commit()
    return jsonify({"msg": "Appointment completed", "treatment": treat.to_dict()})

@doctor_bp.route("/availability", methods=["POST"])
@login_required
@role_required("doctor")
def add_availability():
    doc = Doctor.query.filter_by(user_id=current_user.id).first()
    data = request.get_json() or {}
    start = data.get("start")
    end = data.get("end")
    if not start or not end:
        return jsonify({"msg": "start and end required"}), 400
    start_dt = datetime.fromisoformat(start)
    end_dt = datetime.fromisoformat(end)
    slot = Availability(doctor_id=doc.id, start=start_dt, end=end_dt)
    db.session.add(slot)
    db.session.commit()
    return jsonify({"msg": "Availability added", "slot": slot.to_dict()}), 201



#---------------------------------------------------------------------------------------------------


# from flask import Blueprint, jsonify, request
# from flask_login import login_required, current_user
# from ..models import Appointment, Treatment
# from ..extensions import db

# doctor_bp = Blueprint("doctor", __name__)

# def doctor_required():
#     return current_user.is_authenticated and current_user.role == "doctor"


# @doctor_bp.route("/dashboard", methods=["GET"])
# @login_required
# def doctor_dashboard():
#     if not doctor_required():
#         return jsonify({"error": "Unauthorized"}), 403

#     appointments = Appointment.query.filter_by(doctor_id=current_user.id).all()
#     data = [
#         {
#             "id": appt.id,
#             "patient_id": appt.patient_id,
#             "status": appt.status,
#             "date": str(appt.date)
#         } for appt in appointments
#     ]
#     return jsonify({"appointments": data}), 200


# @doctor_bp.route("/update_appointment/<int:appointment_id>", methods=["PUT"])
# @login_required
# def update_appointment(appointment_id):
#     if not doctor_required():
#         return jsonify({"error": "Unauthorized"}), 403

#     appt = Appointment.query.get(appointment_id)
#     if not appt:
#         return jsonify({"error": "Appointment not found"}), 404

#     data = request.json
#     appt.status = data.get("status", appt.status)
#     db.session.commit()
#     return jsonify({"message": "Appointment updated"}), 200


# @doctor_bp.route("/add_treatment", methods=["POST"])
# @login_required
# def add_treatment():
#     if not doctor_required():
#         return jsonify({"error": "Unauthorized"}), 403

#     data = request.json
#     treatment = Treatment(
#         appointment_id=data["appointment_id"],
#         description=data["description"],
#         prescription=data["prescription"]
#     )
#     db.session.add(treatment)
#     db.session.commit()
#     return jsonify({"message": "Treatment added"}), 201
