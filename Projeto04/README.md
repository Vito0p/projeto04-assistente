# Projeto 04 - Assistente com Memória

## Como executar

1. Instalar dependências:

```
python -m pip install -r requirements.txt
```

2. Criar arquivo `.env` com sua chave:

```
GEMINI_API_KEY=sua_chave_aqui
```

3. Rodar o programa:

```
python main.py
```

---

## Funcionalidades

### Controle de Memória

* Comando `/limpar` apaga o histórico
* Mensagem exibida: "Memória da conversa apagada."

### Persona do Assistente

* Responde em português
* Explica de forma simples
* Focado em estudantes
* Respostas objetivas

### Limite de Memória

* Guarda no máximo 10 mensagens
* Remove automaticamente as mais antigas

### Funções Python

O sistema executa automaticamente:

* Cálculo de IMC
* Conversão de temperatura
* Geração de senha
* Data atual

### Persistência de Dados

* Histórico salvo em `historico.json`
* Conversas são carregadas ao reiniciar o sistema

---

## Funcionalidades Inovadoras

* Detecção automática de comandos (IMC, temperatura, etc)
* Integração entre IA e funções locais
* Sistema simples de memória persistente

---

## Reflexões

### 1. Se o histórico crescer muito, quais problemas podem ocorrer?

Se o histórico for muito grande, pode:

* Aumentar o custo de uso da API
* Deixar as respostas mais lentas
* Fazer o modelo perder foco na pergunta atual

---

### 2. Por que usar funções Python ao invés do LLM?

Funções Python são melhores porque:

* São mais rápidas
* Não consomem API
* São mais precisas (ex: cálculos)
* Evitam erros do modelo

---

### 3. Quais riscos existem ao deixar o LLM decidir quando usar função?

* O modelo pode interpretar errado a intenção
* Pode não usar a função quando deveria
* Pode gerar respostas incorretas ao invés de executar a lógica correta

---

## Conclusão

O projeto implementa memória, persona, controle de contexto e integração com funções, tornando o assistente mais robusto e útil.

---
