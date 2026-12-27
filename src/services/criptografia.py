from argon2 import PasswordHasher

def criptografia_argon2(dado) -> str:
    hasher = PasswordHasher()
    return hasher.hash(dado)
