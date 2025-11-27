# ============================================================
# Admin endpoints------- doctor, view stat, searchuser


from flask import Blueprint, request, jsonify
from extensions import db
from models import User, Doctor, Patient, Appointment, Treatment
from flask_jwt_extended import jwt_required, get_jwt_identity

# this Blueprint is to grouping admin related route
admin_routes = Blueprint('admin', __name__)

# =========================
# this is to Admin Authentcation
# ============================================================
def requireAdmin():
    # it is for fetch current user id from jwt token
    user_id = get_jwt_identity()
    # tokens store subject as string; convert to int if possible for DB lookup
    try:
        if isinstance(user_id, str) and user_id.isdigit():
            user_id = int(user_id)
    except Exception:
        pass
    user = User.query.get(user_id)
    
    # it is forquick check for admin role
    if not user or user.role != 'admin':
        # return None instead of raising errores to keep control simples
        return None
    return user


# This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.

# this is to Admin Dashbaord Stat
# ============================================================
@admin_routes.route('/dashboard')
@jwt_required()
def adminDashboard():
    # verify admin first before showing dashboard data
    admin = requireAdmin()
    if not admin:
        return jsonify({'error': 'Admin access required'}), 403

    # to preparing few overall counts for dashboard
    # for can be extended later if we add more modules
    stats = {
        'total_doctors': Doctor.query.count(),
        'total_patients': Patient.query.count(),
        'total_appointments': Appointment.query.count(),
        'today_appointments': Appointment.query.filter(
            db.func.date(Appointment.appointment_date) == db.func.date('now')
        ).count()
    }

    # to returning stats as json
    return jsonify(stats), 200




# this is to Get Althe Users
# ============================================================
@admin_routes.route('/users')
@jwt_required()
def getAllUsers():
    # for verify admin before giving all the user data's
    admin = requireAdmin()
    if not admin:
        return jsonify({'error': 'Admin access required'}), 403
    
    # to fetching all users from database
    users = User.query.all()
    # to converting into list of dict for readablity
    return jsonify([user.to_dict() for user in users]), 200




# this is for Get Allthe Doctor
# ============================================================
@admin_routes.route('/doctors')
@jwt_required()
def getAllDoctors():
    # admin validation check
    admin = requireAdmin()
    if not admin:
        return jsonify({'error': 'Admin access required'}), 403

    # getting all doctor list, can later add paginaition
    doctors = Doctor.query.all()
    return jsonify([doctor.to_dict() for doctor in doctors]), 200



# this is to Get Althe Pateints
# ============================================================
@admin_routes.route('/patients')
@jwt_required()
def getAllPatients():
    admin = requireAdmin()
    if not admin:
        return jsonify({'error': 'Admin access required'}), 403

    # it issame logic as doctors, fetching all pateints
    patients = Patient.query.all()
    print("Patients data", patients)
    return jsonify([patient.to_dict() for patient in patients]), 200



# this is to Get Althe @pointments
# ============================================================
@admin_routes.route('/appointments')
@jwt_required()
def getAllAppointments():
    admin = requireAdmin()
    if not admin:
        return jsonify({'error': 'Admin access required'}), 403

    # to getting complete appointment list,,
    # for could add filters later like date, doctor_id etc,
    appointments = Appointment.query.all()
    return jsonify([appointment.to_dict() for appointment in appointments]), 200






#----------------------------===---------===============-------------==============================
# from flask import Blueprint, request, jsonify
# from flask_login import login_required, current_user
# from ..models import User, Appointment
# from ..extensions import db
# admin_bp = Blueprint("admin", __name__)
# def ():
#  return current_user.is_authenticated and current_user.role == "admin"
# @admin_bp.route("/dashboard", methods=["GET"])
# @login_required
# def dashbord():
#  """Return statistics for admin dashboard."""
#  if not admin_required():
# return jsonify({"error": "Unauthorized"}), 403

# total_doctors = User.query.filter_by(role="doctor").count()
# total_patients = Userquery.filter_by(role="patient").count()
#  total_apointments = Appointment.query.count()
#  reurn jsonify({
# "total_doctors": total_doctors,
#  "total_atients": total_patients,
#  otal_appointments": total_appointments
#  }), 200
# @admin_bp.route("/add_doctor", methods=["POST"])
# @login_required
# def add_dctor():
#   not admin_required():
#  eturn jsonify({"error": "Unauthorized"}), 403

# data = request.json
#  if not all(k in data for k in ("name", "email", "password", "specialization")):
#  return jsonify({"eror": "Missing required fields"}), 400
#   if User.query.filter_by(email=data["email"]).first():
#   return jsonify({"error": "Doctor already exists"}), 400
#new_doctor = User(
#    name=data["name"],
#    email=dat["email"],
#  passwrd=data["password"],
#   role="doctor",
#  specialization=data["specialization"]
#     )
#  db.session.add(new_doctor)
#  db.session.commit()
#  return jonify({"message": "Doctor added successfully"}), 201
# @admin_bp.route("/remove_user/<int:user_id>", methods=["DELETE"])
# @login_required
# def remove_user(user_id):
#     if not admin_required():
#    return jsonfy({"error": "Unauthorized"}), 403
#  user = User.query.get(user_id)
#  if not user
#  return jsonify({"error": "User not found"}), 404
#  db.session.commit()
#  return jsonify({"message": f"User {user.name} removed successfully"}), 200
