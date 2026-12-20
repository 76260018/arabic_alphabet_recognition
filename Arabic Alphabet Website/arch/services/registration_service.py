from sqlalchemy.exc import IntegrityError

from arch.repositories.student_repository import add_student, get_by_username, get_by_email
from arch.security.password_hasher import hash_password


class RegistrationError(Exception):
    pass


def register_student(username: str, email: str, password: str):
    username = username.strip().lower()
    email = email.strip().lower()

    if get_by_username(username) is not None:
        raise RegistrationError("Username is already taken")

    if get_by_email(email) is not None:
        raise RegistrationError("Email is already registered")

    password_hash = hash_password(password)

    try:
        return add_student(username, email, password_hash)
    except IntegrityError:
        raise RegistrationError("Username or email is already registered")