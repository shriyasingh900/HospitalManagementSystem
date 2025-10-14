# Admin endpoints--- doctor, view stats, search users


from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from ..extensions import db
from ..models import User, Doctor, Patient, Appointment
from ..utils import role_required
from werkzeug.security import generate_password_hash

admin_bp = Blueprint("admin_bp", __name__)

@admin_bp.route("/dashboard", methods=["GET"])
@login_required
@role_required("admin")
def dashboard():
    # simple counts forthr admin dashboard
    doctors = Doctor.query.count()
    patients = Patient.query.count()
    appointments = Appointment.query.count()
    return jsonify({"doctors": doctors, "patients": patients, "appointments": appointments})

@admin_bp.route("/doctors", methods=["POST"])
@login_required
@role_required("admin")
def add_doctor():
    data = request.get_json() or {}
    username = data.get("username")
    email = data.get("email")
    password = data.get("password") or "changeme123"
    full_name = data.get("full_name") or username
    specialization = data.get("specialization")

    if User.query.filter((User.username==username)|(User.email==email)).first():
        return jsonify({"msg": "User exists"}), 400

    user = User(username=username, email=email, role="doctor")
    user.set_password(password)
    db.session.add(user)
    db.session.flush()

    doc = Doctor(user_id=user.id, full_name=full_name, specialization=specialization, email=email, phone=data.get("phone"))
    db.session.add(doc)
    db.session.commit()
    return jsonify({"msg": "Doctor added", "doctor": doc.to_dict()}), 201

@admin_bp.route("/patients/search", methods=["GET"])
@login_required
@role_required("admin")
def search_patients():
    q = request.args.get("q", "")
    results = Patient.query.filter(Patient.full_name.ilike(f"%{q}%")).all()
    return jsonify([p.to_dict() for p in results])



# from flask import Blueprint, request, jsonify
# from flask_login import login_required, current_user
# from ..models import User, Appointment
# from ..extensions import db
# admin_bp = Blueprint("admin", __name__)
# def admin_required():
#  return current_user.is_authenticated and current_user.role == "admin"
# @admin_bp.route("/dashboard", methods=["GET"])
# @login_required
# def dashboard():
#  """Return statistics for admin dashboard."""
#  if not admin_required():
# return jsonify({"error": "Unauthorized"}), 403

# total_doctors = User.query.filter_by(role="doctor").count()
# total_patients = User.query.filter_by(role="patient").count()
#  total_appointments = Appointment.query.count()
#  reurn jsonify({
# "total_doctors": total_doctors,
#  "total_patients": total_patients,
#  otal_appointments": total_appointments
#  }), 200
# @admin_bp.route("/add_doctor", methods=["POST"])
# @login_required
# def add_doctor():
#   not admin_required():
#  eturn jsonify({"error": "Unauthorized"}), 403

# data = request.json
#  if not all(k in data for k in ("name", "email", "password", "specialization")):
#  return jsonify({"error": "Missing required fields"}), 400
#   if User.query.filter_by(email=data["email"]).first():
#   return jsonify({"error": "Doctor already exists"}), 400
#new_doctor = User(
#    name=data["name"],
#    email=data["email"],
#  password=data["password"],
#   role="doctor",
#  specialization=data["specialization"]
#     )
#  db.session.add(new_doctor)
#  db.session.commit()
#  return jsonify({"message": "Doctor added successfully"}), 201
# @admin_bp.route("/remove_user/<int:user_id>", methods=["DELETE"])
# @login_required
# def remove_user(user_id):
#     if not admin_required():
#    return jsonify({"error": "Unauthorized"}), 403
#  user = User.query.get(user_id)
#  if not user:
#  return jsonify({"error": "User not found"}), 404
#  db.session.commit()
#  return jsonify({"message": f"User {user.name} removed successfully"}), 200
