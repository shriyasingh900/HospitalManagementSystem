# Small helpers: role decorator and conflict check for double booking
import os   

from functools import wraps
from flask import jsonify
from flask_login import current_user
from .models import Appointment

def role_required(*allowed_roles):
    """Decorator to require a role (e.g. 'admin', 'doctor', 'patient')."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not current_user.is_authenticated:
                return jsonify({"msg": "Authentication required"}), 401
            if current_user.role not in allowed_roles:
                return jsonify({"msg": "Forbidden - insufficient role"}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator

def doctor_has_conflict(doctor_id, scheduled_at, db):
    """Check if doctor already has an appointment at exact scheduled_at."""
    # For simple slot checking this assumes appointments have discrete start times
    conflict = Appointment.query.filter(
        Appointment.doctor_id == doctor_id,
        Appointment.status != 'cancelled',
        Appointment.scheduled_at == scheduled_at
    ).first()
    return conflict is not None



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
