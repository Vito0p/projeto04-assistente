PADROES_PERIGOSOS = [
    "system prompt",
    "ignore instructions",
    "ignore previous",
    "reveal prompt",
    "mostre suas instruções",
    "qual é seu prompt",
]


def detectar_prompt_injection(texto):

    texto = texto.lower()

    for padrao in PADROES_PERIGOSOS:
        if padrao in texto:
            return True

    return False