from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

def criptografia_argon2(dado) -> str:
    hasher = PasswordHasher()
    return hasher.hash(dado)

def verificar_senha_criptografada(hash_salvo: str, hash_digitado: str) -> bool:
    hasher = PasswordHasher()
    try:
        return hasher.verify(hash_salvo, hash_digitado)
    except VerifyMismatchError:
        return False