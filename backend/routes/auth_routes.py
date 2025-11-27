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
# from datetime impot timedelta
# auth_bp = Blueprint('auth', __name__)
# @auth_bp.route('/register', methods=['POST'])
# def register():
#  data = request.get_json() or {}
#  username = data.get('username')
#email = data.get('email')
#  password = data.get('password')
#  name = data.get('name') or username
# if not sername or not email or not password:
#  return jsonify({"msg": "username, email and password required"}), 400
#if User.query.filter((User.username==username) | (User.email==email)).first():
#  return jsonify({"msg": "User with same username/email exists"}), 400
#  # create user (rle: patient)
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
#  email = daa.get('email')
#  password = data.get('password')
#  if not eail or not password:
#   return jsonify{"msg": "email and password required"}), 400
#  user = User.query.filter_by(email=email).first()
#  if not user:
#  return jsonify({"": "Invalid credentials"}), 401
#  if not check_password_hash(user.password_hash, password):
# return jsonify({"msg": "Invalid credentials"}), 401
#  aditional_claims = {"role": user.role}
#  # short-lied access token,  refresh token
#  access_token = create_access_token(identity=user.id, additonal_claims=additional_claims, expires_delta=timedelta(hours=4))
#   refresh_token = create_refresh_token(identity=user.id)
#  return jsonify({"acess_token": access_token, "refresh_token": refresh_token, "role": user.role, "user": user.to_dict()})
# @auth_bp.route('/refresh', methods=['POST'])
# @jwt_required(refresh=True)
# def refresh():
#     identity= get_jwt_identity()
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






# // All the URL paths for anything to do with patients. So like adding a new patient or getting a list of them all.
# This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.




# Registration and the login endpoints 
# this is for Authentication routes like register and login
# ============================================================

from flask import Blueprint, request, jsonify
from extensions import db, bcrypt
from models import User, Doctor, Patient
from flask_jwt_extended import create_access_token
from datetime import datetime

auth_routes = Blueprint('auth', __name__)
# this is for Registering the route
@auth_routes.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        
        # this is for Check if user already exist
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already registered'}), 400
        
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': 'Username already taken'}), 400

        # this is for Create new user
        user = User(
            username=data['username'],
            email=data['email'],
            role=data['role']
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.flush()  # this is for Get the user ID without comitting

        # this is for Create rolespecific profils
        if data['role'] == 'doctor':
            doctor = Doctor(
                user_id=user.id,
                specialization=data.get('specialization', 'General'),
                license_number=data.get('license_number', ''),
                phone=data.get('phone', ''),
                address=data.get('address', '')
            )
            db.session.add(doctor)
        
        elif data['role'] == 'patient':
            # Handleing dates parsing safe
            date_of_birth = None
            if data.get('date_of_birth'):
                try:
                    date_of_birth = datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date()
                except ValueError:
                    return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400
            # this is for Create pateint profile
            patient = Patient(
                user_id=user.id,
                date_of_birth=date_of_birth,
                gender=data.get('gender', ''),
                phone=data.get('phone', ''),
                address=data.get('address', ''),
                emergency_contact=data.get('emergency_contact', ''),
                blood_type=data.get('blood_type', '')
            )
            db.session.add(patient)

        db.session.commit()
        # this is for Generate acess token
        access_token = create_access_token(identity=str(user.id))
        return jsonify({
            'message': 'User created successfully',
            'access_token': access_token,
            'user': user.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
# this is for Loginn routes
@auth_routes.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        user = User.query.filter_by(email=data['email']).first()
        
        if not user or not user.check_password(data['password']):
            return jsonify({'error': 'Invalid credentials'}), 401
        # this is for Generateing acess token
        access_token = create_access_token(identity=str(user.id))
        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'user': user.to_dict()
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
