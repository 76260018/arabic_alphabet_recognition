from arch.repositories.student_repository import get_by_username

from arch.security.password_hasher import hash_password, verify_password

class AuthenticationError(Exception):
    pass

dummy_hash = hash_password("dummy-password-for-timing")

def login_student(username: str, password: str):
    username = username.strip().lower()
    student = get_by_username(username)

    if student is None:
        verify_password(dummy_hash, password)
        raise AuthenticationError("Username or password is incorrect")

    if not verify_password(student.password_hash, password):
        raise AuthenticationError("Username or password is incorrect")

    return student