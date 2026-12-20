from argon2 import PasswordHasher

from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError


hasher = PasswordHasher(time_cost=2, memory_cost=19456, parallelism=1)

def hash_password(password:str) -> str:
    return hasher.hash(password)

def verify_password(password_hash: str, password: str) -> bool:
    try: 
        return hasher.verify(password_hash, password)

    except (VerificationError, InvalidHashError):
        return False
