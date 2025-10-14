# from flask import Blueprint, request, jsonify
# from flask_login import login_user, logout_user, login_required, current_user
# from models import User
# from extensions import db
# auth_bp = Blueprint('auth', __name__)
# # Patient Registration
# @auth_bp.route('/register', methods=['POST'])
# def register():
#     data = request.json
#     if User.query.filter_by(email=data['email']).first():
#  return jsonify({'error': 'Email already registered'}), 400
#     new_user = User(
#   username=data['username'],
#email=data['email'],
#    role='patient'
#     )
#  new_user.set_password(data['password'])
#  db.session.add(new_user)
#  db.session.commit()
# return jsonify({'message': 'Patient registered successfully'}), 201
# # Login (Admin, Doctor, Patient)
# @auth_bp.route('/login', methods=['POST'])
# def login():
#     data = request.json
#     user = User.query.filter_by(email=data['email']).first()
#     if user and user.check_password(data['password']):
#    login_user(user)
#    return jsonify({
#    'message': f'{user.role.capitalize()} logged in',
#   'role': user.role })
#   return jsonify({'error': 'Invalid credentials'}), 401
# # Logout
# @auth_bp.route('/logout', methods=['POST'])
# @login_required
# def logout():
#     logout_user()
#     return jsonify({'message': 'Logged out successfully'})
#---------------------------------------------------------------------------------------------------
# from flask import Blueprint, request, jsonify, current_app
# from extensions import db
# from models import User, Patient, Doctor
# from werkzeug.security import generate_password_hash, check_password_hash
# from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity
# from datetime import timedelta
# auth_bp = Blueprint('auth', __name__)
# @auth_bp.route('/register', methods=['POST'])
# def register():
#  data = request.get_json() or {}
#  username = data.get('username')
#email = data.get('email')
#  password = data.get('password')
#  name = data.get('name') or username
# if not username or not email or not password:
#  return jsonify({"msg": "username, email and password required"}), 400
#if User.query.filter((User.username==username) | (User.email==email)).first():
#  return jsonify({"msg": "User with same username/email exists"}), 400
#  # create user (role: patient)
#   user = User(username=username, email=email, role='patient')
#  user.password_hash = generate_password_hash(password)
#  db.session.add(user)
#  db.session.flush()  # to get user.id
#     # create patient profile
#  patient = Patient(user_id=user.id, name=name, email=email, phone=data.get('phone'), address=data.get('address'))
#  db.session.add(patient)
#  db.session.commit()
#  return jsonify({"msg": "Patient registered", "user": user.to_dict()}), 201
# @auth_bp.route('/login', methods=['POST'])
# def login():
#  data = request.get_json() or {}
#  email = data.get('email')
#  password = data.get('password')
#  if not email or not password:
#   return jsonify({"msg": "email and password required"}), 400
#  user = User.query.filter_by(email=email).first()
#  if not user:
#  return jsonify({"msg": "Invalid credentials"}), 401
#  if not check_password_hash(user.password_hash, password):
# return jsonify({"msg": "Invalid credentials"}), 401
#  aditional_claims = {"role": user.role}
#  # short-lived access token, and refresh token
#  access_token = create_access_token(identity=user.id, additional_claims=additional_claims, expires_delta=timedelta(hours=4))
#   refresh_token = create_refresh_token(identity=user.id)
#  return jsonify({"access_token": access_token, "refresh_token": refresh_token, "role": user.role, "user": user.to_dict()})
# @auth_bp.route('/refresh', methods=['POST'])
# @jwt_required(refresh=True)
# def refresh():
#     identity = get_jwt_identity()
#  user = User.query.get(identity)
#  additional_claims = {"role": user.role}
#     access_token = create_access_token(identity=identity, additional_claims=additional_claims)
#  return jsonify({"access_token": access_token})
# @auth_bp.route('/me', methods=['GET'])
# @jwt_required()
# def me():
#  userid = get_jwt_identity()
#  user = User.query.get(userid)
#  if not user:
#  return jsonify({"msg": "User not found"}), 404
#  return jsonify({"user": user.to_dict()})




# Registration and the login endpoints 


from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user
from ..extensions import db
from ..models import User, Patient, Doctor

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/register", methods=["POST"])
def register_patient():
    """Register a new patient user and create patient profile."""
    data = request.get_json() or {}
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    fullname = data.get("fullname") or username

    if not username or not email or not password:
        return jsonify({"msg": "username, email, password required"}), 400
    if User.query.filter((User.username==username) | (User.email==email)).first():
        return jsonify({"msg": "User exists"}), 400

    user = User(username=username, email=email, role="patient")
    user.set_password(password)
    db.session.add(user)
    db.session.flush()  # to get the user.id

    patient = Patient(user_id=user.id, full_name=fullname, phone=data.get("phone"), address=data.get("address"))
    db.session.add(patient)
    db.session.commit()

    return jsonify({"msg": "Patient registered", "user": user.to_dict()}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    """Login endpoint for all roles. Uses flask-login sessions."""
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")
    if not email or not password:
        return jsonify({"msg": "email and password required"}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password):
        return jsonify({"msg": "Invalid credentials"}), 401

    login_user(user)
    return jsonify({"msg": f"{user.role} logged in", "user": user.to_dict()}), 200

@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    return jsonify({"msg": "Logged out"}), 200

@auth_bp.route("/me", methods=["GET"])
@login_required
def me():
    return jsonify({"user": current_user.to_dict()}), 200

