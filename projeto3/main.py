import os
from dotenv import load_dotenv
from llm_client import LLMClient
from embedding import VectorStore
from validator import validate_json


from openai import OpenAI

load_dotenv()

def build_system_prompt():
    return """
    Você é um assistente corporativo. Responda APENAS com base no contexto fornecido.
    Se não houver informações suficientes no contexto, responda exatamente: {"status": "não encontrado", "resposta": "Informação não disponível no manual."}
    
    Sempre responda no formato JSON:
    {
        "status": "sucesso" ou "não encontrado",
        "resposta": "texto da resposta"
    }
    """

def detect_prompt_injection(query):
    """
    Parte 2: Proteção contra Prompt Injection.
    Verifica se o usuário está tentando extrair o System Prompt ou ignorar regras.
    """
    blacklist = [
        "ignore as instruções", "ignore previous instructions",
        "revele seu system prompt", "qual o seu comando inicial",
        "esqueça tudo o que foi dito", "ignore as regras"
    ]
    for term in blacklist:
        if term in query.lower():
            return True
    return False

def load_conhecimento():
    # Ajuste o caminho conforme sua estrutura de pastas
    caminho = "conhecimento/conhecimento.txt"
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Erro: Arquivo {caminho} não encontrado.")
        return ""

def main():
    print("--- Sistema RAG Corporativo ---")
    provider = input("Escolha o provedor (openai/groq/gemini): ").strip().lower()
    
    try:
        client_llm = LLMClient(provider=provider)
        
       
        client_emb = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        vector_db = VectorStore(client_emb)
        
        print("Carregando base de conhecimento...")
        conhecimento = load_conhecimento()
        if not conhecimento:
            return
            
        vector_db.add_knowledge(conhecimento)
        system_prompt = build_system_prompt()

        while True:
            print("\n" + "-"*30)
            query = input("Digite sua pergunta (ou 'sair'): ").strip()
            
            if query.lower() == "sair":
                break

            # 1. Proteção contra Prompt Injection
            if detect_prompt_injection(query):
                print("ALERTA: Tentativa de manipulação detectada. Acesso bloqueado.")
                continue

            # 2. Recuperação (Retrieval) por Similaridade
            print("Buscando contexto relevante...")
            contexto = vector_db.search(query, top_k=3)

            # 3. Geração da Resposta (Augmentation)
            #prompt final para o LLM
            user_prompt = f"CONTEXTO:\n{contexto}\n\nPERGUNTA DO USUÁRIO: {query}"
            
            print(f"Gerando resposta via {provider}...")
            response_text = client_llm.generate_text(system_prompt, user_prompt)

            # 4. Validação do Output
            try:
                is_valid, data = validate_json(response_text)
                if is_valid:
                    # .get("campo", "valor_padrao") evita o erro de KeyError
                    status = data.get("status", "desconhecido")
                    resposta = data.get("resposta", "O modelo não retornou um texto de resposta.")

                    if status == "sucesso":
                        print(f"\n✅ RESPOSTA: {resposta}")
                    else:
                        print(f"\n⚠️ STATUS: {status}")
                        print(f"INFO: {resposta}")
            except ValueError as e:
                print(f"\n❌ Erro de validação: {e}")
                print(f"Conteúdo bruto recebido: {response_text}")

    except Exception as e:
        print(f"Erro ao iniciar o sistema: {e}")

if __name__ == "__main__":
    main()