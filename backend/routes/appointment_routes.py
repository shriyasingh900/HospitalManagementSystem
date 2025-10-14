# backend/routes/appointment_routes.py
# General appointment endpoints (admin/doctor can view all)

from flask import Blueprint, jsonify
from flask_login import login_required, current_user
from ..models import Appointment
from ..utils import role_required

appointment_bp = Blueprint("appointment_bp", __name__)

@appointment_bp.route("/all", methods=["GET"])
@login_required
def all_appointments():
    # only admin and doctor should see all appointments
    if current_user.role not in ("admin", "doctor"):
        return {"msg": "Forbidden"}, 403
    appts = Appointment.query.order_by(Appointment.scheduled_at.desc()).all()
    return jsonify([a.to_dict() for a in appts])



#----------------------------------------------------------------------------------------------------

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
