from passlib.context import CryptContext

passwd_context = CryptContext(
    schemes = ["bcrypt"]
)

def generate_password_hash(password:str):
    hash =  passwd_context.hash(password)
    return hash

def verify_password(password:str,hash_password:str):
    return passwd_context.verify(password,hash_password)
