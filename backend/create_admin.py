# from app import create_app, db
# from models import Us
# app = create_app()
# with app.app_context():
#   # Check if an admin already exists
#   admin = User.query.filter_by(role="admin").first()
#    f not admin:
#  admin = User(
#  username="admin",
#     email="admin@hms.com",
#      role="dmin"
#         )
#         admin.set_password("admin123")  # Default password
#         db.session.add(admin)
#         db.sessi.commit()
#         print(" Admin ser created successfully!")
#     else:
#         print(" Admin already exists!")
# ""
# Run this once after migrations to create a default admin.
# pythobackend/create_admin.py
# """
# from app import create_app
# from extensions iport db
# from models import User
# from werkzeug.security import generate_password_hash
# app = create_app()
# with app.app_context():
#     if not User.query.filter_by(role='admin').first():
#      admin = User(username='', email='admin@hms.com', role='admin')
#     admin.password_hash = generate_password_hash('admin123')
#    db.session.add(admin)
#   db.session.commit()
#    print("Admin created with email admin@hms.com, password admin123")
#   else:
#  print("Admin already exists")



# Run once after migrations to create initial admin

from .app import create_app
from .extensions import db
from .models import User
from werkzeug.security import generate_password_hash
app = create_app()
with app.app_context():
    if not User.query.filter_by(role="admin").first():
        admin = User(username="admin", email="admin@hms.com", role="admin")
        admin.password_hash = generate_password_hash("admin123")
        db.session.add(admin)
        db.session.commit()
        print("Admin created: admin@hms.com / admin123")
    else:
        print("Admin already exists")
