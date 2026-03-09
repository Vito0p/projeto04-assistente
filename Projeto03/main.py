from retriever import indexar_conhecimento, buscar_contexto
from security import detectar_prompt_injection
from prompt import criar_prompt
from llm_client import gerar_resposta
from validator import validar_resposta

print("Inicializando base de conhecimento...")

indexar_conhecimento()

print("Sistema pronto.")

while True:

    pergunta = input("\nPergunta: ")

    if detectar_prompt_injection(pergunta):

        print(" Solicitação bloqueada por segurança.")
        continue

    contexto = buscar_contexto(pergunta)

    prompt = criar_prompt(contexto, pergunta)

    resposta = gerar_resposta(prompt)

    resposta = validar_resposta(resposta)

    print("\nResposta:", resposta)
