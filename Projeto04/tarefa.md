DESAFIO AULA 04 - Assistente com Memória
Evoluir o chatbot desenvolvido em aula, adicionando funcionalidades que tornam a aplicação mais útil e robusta.

O que deve ser feito
 Parte 1 - Controle de Memória -> Implementar comando /limparpara apagar histórico
 Parte 1 - Controle de Memória -> Assistente informa "Memória da conversa apagada."
 Parte 2 - Persona do Assistente -> Adicionar mensagem de sistema definindo comportamento
 Parte 2 - Persona do Assistente -> Respostas devem refletir a personalidade definida
 Parte 3 - Limite de Memória -> Implementar limite de histórico (máximo últimas 10 mensagens)
 Parte 3 - Limite de Memória -> Remover mensagens mais antigas quando limite ultrapassado
 Parte 4 - Integração de Funções Python -> Implementar pelo menos 2 funções (idade calculada, conversor de temperatura, gerador de senha, cálculo de IMC, etc)
 Parte 4 - Integração de Funções Python -> Usar a função correta quando a pergunta é exigida
 Parte 5 - Persistência de Dados -> Salvar histórico em arquivo JSON
 Parte 5 - Persistência de Dados -> Carregar histórico ao reiniciar programa
Dicas
Use uma persona para manter a coerência das respostas
Implemente um gerenciador de memória para controlar o histórico
Teste o comportamento com múltiplas conversas
Mantenha o JSON em formato legível
Identifique quando uma pergunta do usuário requer uma função específica e execute-a automaticamente
Entrega
código fonte
pequeno README explicando como executar, funcionalidades inovadoras, reflexões e dificuldades
Reflexão
Inclua no README
Se o histórico crescer muito, quais problemas podem ocorrer no uso de LLMs?
Por que algumas tarefas são melhores resolvidas por funções Python do que pelo próprio LLM?
Quais riscos existem ao deixar que o LLM tome decisões sobre quando usar uma função?