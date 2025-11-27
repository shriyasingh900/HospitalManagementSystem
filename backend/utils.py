# ====Small helpers---= role decorotor and conflict checking to double booking


from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function
# To simple slot checking it asumes apointment have discrete start timeing_____
def doctor_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'doctor':
            flash('Doctor access required.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function
# To simple slot checking it asumes apointment have discrete start timeing------
def patient_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'patient':
            flash('Patient access required.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function





# This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.

#+++++++++++++====================-------------------------------------------------------------------------------
# from functools import wraps
# from flask_jwt_extended import verify_jwt_in_request, get_jwt
# from flask import jsonify

# def role_required(*roles):
# def wrapper(fn):
#    @wraps(fn)
#   def decorator(*args, **kwargs):
#   verify_jwt_in_request()
#   claims = get_jwt()
#    if 'role' not in claims or claims['role'] not in roles:
#    return jsonify({"msg": "Forbidden - role required"}), 403
#    return fn(*args, **kwargs)
#    return decorator
#    return wrapper
# # double booking preventive check (in appointment routes we'll call this)
# def check_doctor_conflict(doctor, start_dt, end_dt, db):
#     # Returns True if conflict exists
#     from models import Appointment
#     q = Appointment.query.filter(
#     Appointment.doctor_id == doctor.id,
#     Appointment.status != 'cancelled',
#    Appointment.scheduled_at >= start_dt - db.func.strftime('%s','1970-01-01'),  # not ideal but we'll use a simpler check below
#  )
## Simpler: check where scheduled_at is between start_dt and end_dt
# conlict = Appointment.query.filter(
#  Appointment.doctor_id == doctor.id,
#  Appointment.status != 'cancelled',
#   Appointment.scheduled_at >= start_dt,
#  Appointment.scheduled_at < end_dt
#  ).first()
# return conflict is not None
