import string
from datetime import datetime

class Validador():

    @staticmethod
    def validar_nick(dado: str) -> bool:
        if len(dado) >= 3:
            return True
        return False

    @staticmethod
    def validar_data(dado: str) -> bool:
        dado = datetime.strptime(dado, "%d/%m/%Y")
        data_atual = datetime.today()

        idade = data_atual.year - dado.year - ((data_atual.month, data_atual.day) < (dado.month, dado.day))
        if idade >= 6:
            return True
        return False

    @staticmethod
    def validar_senha(dado: str) -> bool:
        maiuscula_senha = any(c.isupper() for c in dado)
        numero_senha = any(c.isdigit() for c in dado)
        caracter_senha = any(c in string.punctuation for c in dado)
        espaco_senha = " " not in dado
        tamanho_senha = len(dado) >= 8

        if maiuscula_senha and numero_senha and caracter_senha and espaco_senha and tamanho_senha:
            return True
        return False
