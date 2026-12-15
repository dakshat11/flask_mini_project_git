from flask import Blueprint, render_template, request
# from flask_login import login_user, logout_user, login_required, current_user
from dependencies import db
from models import User, Student
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, create_refresh_token


router = Blueprint("api", __name__)

# ---------------- API Routes ----------------

# ---------------- User API ----------------
@router.post("/register")
def add_user():
    data = request.get_json()
    if not data or not data.get("first_name"):
        return {"error": "Fill the proper data"}, 400

    user = User(first_name=data["first_name"], last_name=data.get("last_name"),
                email=data.get("email"), phone=data.get("phone"))
    user.set_password(data.get("password"))
    db.session.add(user)
    db.session.commit()
    return user.to_dict(), 201

@router.post("/login")
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data.get("email")).first()

    if not user or not user.check_password(data.get("password")):
        return {"error": "Invalid email or password"}, 401

    # login_user(user)
    access_token = create_access_token(identity=str(user.id))
    refresh_token = create_refresh_token(identity=str(user.id))
    return {"message": "Logged in successfully", "user": user.to_dict(),
             "access_token": access_token, "refresh_token": refresh_token}, 200

# @router.post("/logout")
# @
# def logout():
#     logout_user()
#     return {"message": "Logged out successfully"}, 200

# @router.get("/current_user")
# @login_required
# def get_current_user():
#     return {"user": current_user.to_dict()}


# ---------------- Students API ----------------
@router.get("/students")
@jwt_required()
def get_students():
    students = db.session.execute(db.select(Student)).scalars().all()
    return [s.to_dict() for s in students]

@router.get("/students/<int:student_id>")
def get_one_student(student_id):
    student = db.session.get(Student, student_id)
    if student is None:
        return {"error": "Student not found"}, 404
    return student.to_dict()

@router.post("/students")
def add_student():
    data = request.get_json()
    if not data or not data.get("name"):
        return {"error": "name is required"}, 400
    student = Student(name=data["name"], city=data.get("city"))
    db.session.add(student)
    db.session.commit()
    return student.to_dict(), 201

@router.put("/students/<int:student_id>")
def replace_student(student_id):
    student = db.session.get(Student, student_id)
    if student is None:
        return {"error": "Student not found"}, 404
    data = request.get_json()
    student.name = data.get("name")
    student.city = data.get("city")
    db.session.commit()
    return student.to_dict()

@router.delete("/students/<int:student_id>")
def delete_student(student_id):
    student = db.session.get(Student, student_id)
    if student is None:
        return {"error": "Student not found"}, 404
    db.session.delete(student)
    db.session.commit()
    return {"message": "Student deleted"}


def register_routes(app):
    pass