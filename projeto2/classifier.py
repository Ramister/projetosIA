import json
from llm_client import gerar_resposta
from google.genai import types

# Definição das categorias permitidas (Requisito de Validação)
CATEGORIAS = ["Suporte", "Vendas", "Financeiro", "Geral"]

def classificar_mensagem(mensagem, temperature=0.1):
    """
    Coordena a classificação da mensagem, definindo o prompt e 
    solicitando o formato JSON para facilitar o parser.
    """
    
    # Prompt Estruturado (Upgrade: Inclui Score de Confiança e Explicação)
    prompt = f"""
    Atue como um classificador de tickets de atendimento ao cliente.
    Categorias permitidas: {', '.join(CATEGORIAS)}.
    
    Analise a mensagem do cliente e retorne obrigatoriamente um JSON no seguinte formato:
    {{
        "categoria": "escolha uma das categorias permitidas",
        "confianca": valor entre 0 e 1,
        "motivo": "breve explicação do porquê desta classificação"
    }}
    
    Mensagem do cliente: "{mensagem}"
    """
    
    # Configuração para garantir que a resposta seja um JSON puro
    # Isso evita que o modelo mande textos extras como "Aqui está o JSON:"
    try:
        # llm_client passando o response_mime_type
        resposta_bruta = gerar_resposta(
            prompt, 
            temperature=temperature, 
            response_mime_type="application/json"
        )
        
        return resposta_bruta

    except Exception as e:
        # Fallback de erro para evitar que o sistema pare
        return json.dumps({
            "categoria": "Geral",
            "confianca": 0.0,
            "motivo": f"Erro na chamada da API: {str(e)}"
        })

if __name__ == "__main__":
    # Teste rápido isolado
    teste = "Quero cancelar meu plano agora"
    print(classificar_mensagem(teste))