# Meus Projetos de IA 🤖

Repositório destinado ao estudo e implementação de agentes e sistemas utilizando Inteligência Artificial Generativa.

---

## 🚀 Projeto 3: RAG Corporativo (Retrieval-Augmented Generation)
Um sistema avançado de perguntas e respostas que consulta documentos locais antes de responder.

### 🛠️ Tecnologias e Ferramentas
* **LLMs:** OpenAI (GPT), Groq (Llama 3), Google (Gemini 2.0).
* **Embeddings:** OpenAI `text-embedding-3-small`.
* **Busca Semântica:** Similaridade de Cosseno com `scikit-learn` e `numpy`.
* **Leitura de Arquivos:** Suporte a múltiplos arquivos `.txt` e `.pdf` (`PyPDF2`).

### 💡 Funcionalidades
* **Busca Vetorial:** Encontra respostas mesmo que as palavras da pergunta não sejam idênticas às do manual.
* **Proteção de Prompt:** Filtros contra Prompt Injection.
* **Validação JSON:** Garante que a IA responda sempre em um formato estruturado.

---

## 📋 Projeto 2: Classificador de Itens
Agente focado em classificação e processamento de dados estruturados com validação de saída.

---

## 🛠️ Como rodar o Projeto 3
1. Acesse a pasta: `cd projeto3`
2. Crie o `.env` com suas chaves: `OPENAI_API_KEY`, `GROQ_API_KEY`, `GEMINI_API_KEY`.
3. Instale as dependências: `pip install -r requirements.txt`
4. Execute: `python main.py`