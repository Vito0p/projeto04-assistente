def criar_prompt(contexto, pergunta):

    contexto_texto = "\n".join(contexto)

    return f"""
Use apenas o contexto abaixo para responder a pergunta do usuário.

Contexto:
{contexto_texto}

Pergunta:
{pergunta}
"""