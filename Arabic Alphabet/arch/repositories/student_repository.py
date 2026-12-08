from sqlalchemy import select

from arch.database.database import SessionLocal
from arch.database.models import Student


def add_student(username, email, password_hash):
    with SessionLocal() as session:
        student = Student(
            username=username,
            email=email,
            password_hash=password_hash,
        )
        session.add(student)
        session.commit()
        return student


def get_by_username(username):
    with SessionLocal() as session:
        query = select(Student).where(Student.username == username)
        return session.scalars(query).first()


def get_by_email(email):
    with SessionLocal() as session:
        query = select(Student).where(Student.email == email)
        return session.scalars(query).first()


