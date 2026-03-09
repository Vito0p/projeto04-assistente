import os

base_conhecimento = []


def carregar_conhecimento():

    with open("conhecimento/conhecimento.txt", "r", encoding="utf-8") as f:
        linhas = f.readlines()

    return [linha.strip() for linha in linhas if linha.strip()]


def indexar_conhecimento():

    global base_conhecimento

    base_conhecimento = carregar_conhecimento()


def calcular_similaridade(pergunta, texto):

    pergunta_palavras = set(pergunta.lower().split())
    texto_palavras = set(texto.lower().split())

    intersecao = pergunta_palavras.intersection(texto_palavras)

    return len(intersecao)


def buscar_contexto(pergunta):

    scores = []

    for texto in base_conhecimento:

        score = calcular_similaridade(pergunta, texto)

        scores.append((score, texto))

    scores.sort(reverse=True)

    return [texto for _, texto in scores[:2]]