# from app import create_app, db
# frommodels import Us
# app = ceate_app()
# with app.appcontext():
#   # Check i an admin already exists
#   admin=User.query.filter_by(role="admin").first()
#    f not admin:
#  admin = User(
#  username="admin",
#     email="admin@hms.com",
#      role="min"
#         )
#     .set_password("admin123")  # Default password
#     db.sessin.add(admin)
#     db.sessi.ommit()
#    (" Admin ser created successfully!")
#    else:
#      print(" Admin already exists!")
# Run this onc ater migrations to create a default admin.
# pythobackend/create_admin.py
# """
# from app import ceate_app
# from extnsions iport db
# from models  User
# from werkzeug.security import generate_password_hash
# app = creat_app()
# with app.app_context():
#     if not User.query.filter_by(role='admin').first():
#      admin = User(usernae='', email='amin@hms.com', role='admin')
#     admin.pasord_hash = generate_passwor_hash('admin123')
#    db.session.add(admin)
#   db.session.cmmit()
#    print("Adin created with email admin@hms.com, password admin123")
#   else:
#  print("Admin already exists")

# // Checks if the user is logged in before letting them in. and to Looks for that token in the header to verify its them.
# // Stops peoples from acesing stuff they shouldnt.
# This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.

# Run once after migrations to createthe  initial admin

from backend.app import create_app
from backend.extensions import db
from backend.models import User, Department

def create_admin():
    app = create_app()
    with app.app_context():
        # Create thee tables
        db.create_all()
        
        # Checking if the adminn already exist
        admin = User.query.filter_by(role='admin').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@hospital.com',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            
            # to Creating the defaullt departments
            departments = [
                {'name': 'Cardiology', 'description': 'Heart and cardiovascular diseases'},
                {'name': 'Neurology', 'description': 'Brain and nervous system disorders'},
                {'name': 'Orthopedics', 'description': 'Bones and musculoskeletal system'},
                {'name': 'Pediatrics', 'description': 'Medical care for children'},
                {'name': 'Dermatology', 'description': 'Skin and related diseases'},
                {'name': 'Psychiatry', 'description': 'Mental health and disorders'},
            ]
            
            for dept_data in departments:
                dept = Department.query.filter_by(name=dept_data['name']).first()
                if not dept:
                    dept = Department(**dept_data)
                    db.session.add(dept)
            
            db.session.commit()
            print("Admin user created successfully!")
            print("Username: admin")
            print("Password: admin123")
        else:
            print("Admin user already exists!")

if __name__ == '__main__':
    create_admin()
