import datetime
import random
import string

def data_atual():
    return str(datetime.date.today())

def gerar_senha(tamanho=8):
    caracteres = string.ascii_letters + string.digits
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return f"Sua senha gerada é: {senha}"