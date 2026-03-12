# 🚀 Desafio: Astro Assistant (Chatbot com Memória e Funções)

Este projeto é uma evolução de um chatbot simples para um assistente inteligente capaz de gerir o seu próprio contexto, persistir dados e executar funções lógicas em Python para garantir precisão em tarefas específicas.

## 🛠️ Funcionalidades Implementadas

### 1. Controle de Memória (Parte 1 e 3)
- **Comando `/limpar`**: Apaga todo o histórico de conversas local e no ficheiro JSON. O assistente confirma a ação com a mensagem: *"Memória da conversa apagada."*
- **Limite de Mensagens**: O sistema mantém apenas as **últimas 10 mensagens** (janela deslizante). Isso otimiza o uso de tokens da API e evita que o modelo se perca em contextos muito longos.

### 2. Persona do Assistente (Parte 2)
- **Identidade**: O assistente responde como **"Astro"**, um guia técnico com temática espacial.
- **Configuração**: Implementado através de uma `system message` que molda o comportamento e o tom de voz das respostas.

### 3. Integração de Funções Python (Parte 4)
O código identifica a intenção do utilizador e executa código Python nativo para:
- **Data Atual**: Retorna o dia exato do sistema (contornando o limite de conhecimento da IA).
- **Cálculo de IMC**: Executa cálculos matemáticos determinísticos de peso e altura.
- **Gerador de Senhas**: Cria sequências seguras de caracteres aleatórios.

### 4. Persistência de Dados (Parte 5)
- O histórico é guardado automaticamente num ficheiro `historico.json`.
- Ao reiniciar o programa, o Astro lê este ficheiro e retoma a conversa exatamente de onde parou.

---

## 📂 Estrutura do Projeto
- `main.py`: Código principal com a lógica do chat e gestão de memória.
- `tools.py`: Contém as funções Python auxiliares (Data, IMC, etc).
- `.env`: Armazena de forma segura a sua `OPENAI_API_KEY`.
- `historico.json`: Ficheiro gerado automaticamente para guardar a memória do chat.

---

## 🧠 Reflexão Teórica

### 1. Problemas de um histórico muito grande em LLMs
Quanto maior o histórico, maior o custo da operação (pagamento por token). Além disso, contextos excessivos podem causar o fenómeno de "degradação de atenção", onde o modelo começa a ignorar instruções importantes ou alucinar informações para tentar conciliar dados antigos com os novos.

### 2. Por que usar funções Python em vez do LLM?
As LLMs são modelos probabilísticos (preveem a próxima palavra), o que as torna pouco confiáveis para matemática precisa ou geração de dados aleatórios reais. Funções Python são **determinísticas**: para os mesmos dados de entrada, o resultado será sempre 100% correto e exato.

### 3. Riscos de deixar o LLM decidir sobre o uso de funções
Existe o risco de execução indesejada se a IA interpretar mal uma frase ambígua. Além disso, sem validações rígidas, um utilizador poderia tentar um ataque de *Prompt Injection* para manipular os parâmetros da função Python e aceder a dados do sistema ou causar erros de execução.

---

## 🚀 Como Executar
1. Instale as bibliotecas necessárias: `pip install openai python-dotenv`
2. Configure a sua chave no ficheiro `.env`.
3. Execute: `python main.py`
