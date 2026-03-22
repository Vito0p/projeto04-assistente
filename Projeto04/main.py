import google.generativeai as genai
import os
import json
import re
from dotenv import load_dotenv
from tools import data_atual, gerar_senha

# ---------------------------
# CONFIG
# ---------------------------

print("Programa iniciado")

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERRO: API KEY não encontrada no .env")
    input("Pressione ENTER para sair...")
    exit()

genai.configure(api_key=api_key)

modelo = genai.GenerativeModel("gemini-2.5-flash")

HISTORICO_ARQUIVO = "historico.json"
LIMITE_MEMORIA = 10

# ---------------------------
# FUNÇÕES
# ---------------------------

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)

    if imc < 18.5:
        categoria = "Abaixo do peso"
    elif imc < 25:
        categoria = "Peso normal"
    elif imc < 30:
        categoria = "Sobrepeso"
    else:
        categoria = "Obesidade"

    return f"Seu IMC é {imc:.2f} ({categoria})."


def converter_temperatura(valor, origem, destino):

    if origem == "c" and destino == "f":
        resultado = (valor * 9/5) + 32

    elif origem == "f" and destino == "c":
        resultado = (valor - 32) * 5/9

    else:
        return "Conversão não suportada."

    return f"{valor}°{origem.upper()} equivalem a {resultado:.2f}°{destino.upper()}"


# ---------------------------
# HISTÓRICO
# ---------------------------

def carregar_historico():

    if os.path.exists(HISTORICO_ARQUIVO):
        with open(HISTORICO_ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)

    return []


def salvar_historico(hist):

    with open(HISTORICO_ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(hist, f, indent=4, ensure_ascii=False)


historico = carregar_historico()

# ---------------------------
# PERSONA
# ---------------------------

system_prompt = """
Você é um assistente virtual educado, claro e prestativo.
Responda sempre em português.
Explique de forma simples para estudantes.
Seja direto e útil.
"""

print("Assistente iniciado.")
print("Digite /limpar para apagar memória.")
print("Digite Ctrl+C para sair.\n")

# ---------------------------
# LOOP
# ---------------------------

while True:

    pergunta = input("Pergunta: ")

    # LIMPAR MEMÓRIA
    if pergunta == "/limpar":
        historico = []
        salvar_historico(historico)
        print("Memória da conversa apagada.\n")
        continue

    # IMC
    imc_match = re.search(r"imc.*?(\d+\.?\d*).*?(\d+\.?\d*)", pergunta.lower())

    if imc_match:
        peso = float(imc_match.group(1))
        altura = float(imc_match.group(2))

        resposta = calcular_imc(peso, altura)

        print("\nResposta:", resposta, "\n")

        historico.append({"user": pergunta, "assistant": resposta})
        salvar_historico(historico)
        continue

    # TEMPERATURA
    temp_match = re.search(r"(\d+\.?\d*)\s*(c|f).*?(c|f)", pergunta.lower())

    if temp_match:
        valor = float(temp_match.group(1))
        origem = temp_match.group(2)
        destino = temp_match.group(3)

        resposta = converter_temperatura(valor, origem, destino)

        print("\nResposta:", resposta, "\n")

        historico.append({"user": pergunta, "assistant": resposta})
        salvar_historico(historico)
        continue

    # DATA
    if "data" in pergunta.lower():
        resposta = data_atual()

        print("\nResposta:", resposta, "\n")

        historico.append({"user": pergunta, "assistant": resposta})
        salvar_historico(historico)
        continue

    # SENHA
    if "senha" in pergunta.lower():
        resposta = gerar_senha()

        print("\nResposta:", resposta, "\n")

        historico.append({"user": pergunta, "assistant": resposta})
        salvar_historico(historico)
        continue

    # LIMITE MEMÓRIA
    if len(historico) > LIMITE_MEMORIA:
        historico = historico[-LIMITE_MEMORIA:]

    # CONTEXTO
    conversa = system_prompt + "\n"

    for msg in historico:
        conversa += f"Usuário: {msg['user']}\nAssistente: {msg['assistant']}\n"

    conversa += f"Usuário: {pergunta}"

    # GEMINI
    try:
        resposta = modelo.generate_content(conversa)
        texto = resposta.text
    except Exception as e:
        print("Erro:", e)
        texto = "Erro ao gerar resposta."

    print("\nResposta:", texto, "\n")

    historico.append({
        "user": pergunta,
        "assistant": texto
    })

    salvar_historico(historico)