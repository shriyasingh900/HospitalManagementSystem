# backend/routes/appointment_routes.py
# General appointment endpoints (admin and doctor can view all of it)

from flask import jsonify
from backend.models import Appointment
from backend.utils import admin_required

def init_appointment_routes(app):
    # this is to Endpoint to get all apointment-------admin only
    @app.route('/api/appointments')
    @admin_required
    def api_appointments():
        appointments = Appointment.query.all()
        result = []
        for appointment in appointments:
            result.append({
                'id': appointment.id,
                'patient_name': appointment.patient.user.username,
                'doctor_name': appointment.doctor.user.username,
                'date': appointment.appointment_date.strftime('%Y-%m-%d'),
                'time': appointment.appointment_time.strftime('%H:%M'),
                'status': appointment.status
            })
        return jsonify(result)





# // to Schema for apointments, links a patient to a doctor ad make stores the date and time and what the appointment is for.
# This is my Hospital Management System project.   It contains basic code to demonstrate a simple UI and functionality. 
#----------------------------------------------------------------------------------------------------
#________________________________________________________________________________________________________________-
# from flask import Blueprint, jsonify, request
# from flask_login import login_required, current_user
# from ..models import Appointment
# from ..extensions import db

# appointment_bp = Blueprint("appointment", __name__)

# @appointment_bp.route("/all", methods=["GET"])
# @login_required
# def get_all():
#  """Admin/Doctor can view all appointments."""
#     if current_user.role not in ["admin", "doctor"]:
#      return jsonify({"error": "Unauthorized"}), 403
#     appointments = Appointment.query.all()
#     data = [
#         {
#    "id": a.id,
#      "doctor_id": a.doctor_id,
#      "patient_id": a.patient_id,
#     "status": a.status,
#     "date": str(a.date)
#       } for a in appointments
#     ]
#  return jsonify(data), 200
# @appointment_bp.route("/<int:appointment_id>", methods=["GET"])
# @login_required
# def get_appointment(appointment_id):
#  appt = Appointment.query.get(appointment_id)
#  if not appt:
#   return jsonify({"error": "Not found"}), 404
#     return jsonify({
#    "id": appt.id,
#    "doctor_id": appt.doctor_id,
#   "patient_id": appt.patient_id,
#   "status": appt.status,
#   "date": str(appt.date)
#   }), 200
