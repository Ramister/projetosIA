import os
import json
import datetime
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Configurações
CLIENT = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODELO = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
ARQUIVO_HISTORICO = "historico.json"
LIMITE_MEMORIA = 10

# Persona do Assistente
SYSTEM_PROMPT = {
    "role": "system", 
    "content": "Você é o 'Astro', um assistente técnico, porém bem-humorado e conciso. "
               "Você adora referências espaciais e é muito preciso em cálculos."
}

# --- PARTE 4: Funções Python ---
def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return f"Seu IMC é {imc:.2f}."

def gerar_senha(tamanho=12):
    import string, random
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return f"Senha gerada: {senha}"

# Dicionário para mapear comandos de texto para funções (Simulação de Tool Use)
FUNCOES_DISPONIVEIS = {
    "imc": calcular_imc,
    "senha": gerar_senha
}

# --- PARTE 5: Persistência de Dados ---
def carregar_historico():
    data_hoje = datetime.datetime.now().strftime("%d de %B de %Y")
    prompt_dinamico = {
        "role": "system", 
        "content": f"Você é o 'Astro'... Hoje é {data_hoje}. Adore referências espaciais."
    }
    
    if os.path.exists(ARQUIVO_HISTORICO):
        with open(ARQUIVO_HISTORICO, 'r', encoding='utf-8') as f:
            historico = json.load(f)
            historico[0] = prompt_dinamico # Atualiza o prompt de sistema
            return historico
    return [prompt_dinamico]

def salvar_historico(historico):
    with open(ARQUIVO_HISTORICO, 'w', encoding='utf-8') as f:
        json.dump(historico, f, indent=4, ensure_ascii=False)

# --- PARTE 3: Limite de Memória ---
def gerenciar_tamanho_memoria(historico):
    # Mantém o System Prompt (índice 0) e as últimas X mensagens
    if len(historico) > LIMITE_MEMORIA + 1:
        print("🚀 [Sistema]: Removendo memórias antigas para otimizar propulsão...")
        return [historico[0]] + historico[-(LIMITE_MEMORIA):]
    return historico

def chat():
    historico = carregar_historico()
    print("✨ Astro Online! (Digite /limpar para resetar ou 'sair' para encerrar)")

    while True:
        entrada = input("\nVocê: ").strip()

        if entrada.lower() in ["sair", "exit", "quit"]:
            salvar_historico(historico)
            break
        
        # --- PARTE 1: Controle de Memória ---
        if entrada.lower() == "/limpar":
            historico = [SYSTEM_PROMPT]
            salvar_historico(historico)
            print("Astro: Memória da conversa apagada. Prontos para uma nova missão!")
            continue

        # --- PARTE 4: Integração Automática de Funções ---
        # Lógica simples de gatilho por palavras-chave
        executou_funcao = False
        if "imc" in entrada.lower():
            try:
                # Exemplo simples: 'imc 80 1.80'
                partes = entrada.split()
                res = calcular_imc(float(partes[1]), float(partes[2]))
                print(f"Astro: {res}")
                historico.append({"role": "user", "content": entrada})
                historico.append({"role": "assistant", "content": res})
                executou_funcao = True
            except:
                pass # Se falhar, deixa a LLM tentar responder
        
        if "senha" in entrada.lower() and not executou_funcao:
            res = gerar_senha()
            print(f"Astro: {res}")
            historico.append({"role": "user", "content": entrada})
            historico.append({"role": "assistant", "content": res})
            executou_funcao = True

        if executou_funcao:
            historico = gerenciar_tamanho_memoria(historico)
            salvar_historico(historico)
            continue

        # Chamada padrão da LLM (Parte 2: Persona)
        historico.append({"role": "user", "content": entrada})
        historico = gerenciar_tamanho_memoria(historico)

        try:
            resposta = CLIENT.chat.completions.create(
                model=MODELO,
                messages=historico
            )
            conteudo = resposta.choices[0].message.content
            print(f"Astro: {conteudo}")
            
            historico.append({"role": "assistant", "content": conteudo})
            salvar_historico(historico)
        except Exception as e:
            print(f"Erro na comunicação: {e}")

if __name__ == "__main__":
    chat()