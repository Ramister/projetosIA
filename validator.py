import datetime
import json

# Lista permitida (Requisito 3)
CATEGORIAS_VALIDAS = ["Suporte", "Vendas", "Financeiro", "Geral"]

def parser_json(texto_bruto):
    """
    Tarefa 1: Criar parser JSON.
    Garante que o formato retornado está correto.
    """
    try:
        # Remove possíveis marcações de markdown (```json ... ```) se houver
        limpo = texto_bruto.replace("```json", "").replace("```", "").strip()
        return json.loads(limpo)
    except json.JSONDecodeError:
        return None

def tratar_erro_json(dados_json):
    """
    Tarefa 2: Tratar erro de JSON inválido.
    Captura e processa a ausência de dados.
    """
    if dados_json is None:
        print("Erro: A IA não retornou um JSON válido.")
        return False
    return True

def validar_lista_permitida(categoria):
    """
    Tarefa 3: Criar validação contra lista permitida.
    Garante que não seja inventada uma categoria.
    """
    # Normaliza para comparação (primeira letra maiúscula)
    cat_normalizada = categoria.strip().title()
    if cat_normalizada in CATEGORIAS_VALIDAS:
        return cat_normalizada
    return None

def aplicar_fallback(categoria_validada):
    """
    Tarefa 4: Fallback seguro.
    Mecanismo de tratamento para quando o modelo falhar.
    """
    if categoria_validada is None:
        return "Geral" # Categoria padrão de segurança
    return categoria_validada

def salvar_log_estruturado(mensagem, resultado_ia, categoria_final, status_validacao):
    log_entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "input": mensagem,
        "raw_output": resultado_ia,
        "final_category": categoria_final,
        "is_valid": status_validacao
    }
    
    with open("processamento.log", "a", encoding="utf-8") as f:
        f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")