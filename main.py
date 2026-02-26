from classifier import classificar_mensagem
from validator import parser_json, aplicar_fallback, validar_lista_permitida

# 1. Base de dados de exemplo (Mensagens do cotidiano da empresa)
mensagens_cliente = [
    "Quero contratar o plano premium",
    "O sistema está com erro",
    "Quero cancelar minha assinatura",
    "Quero falar com um atendente",
    "Preciso de ajuda com meu pagamento",
    "Gostaria de atualizar minhas informações de conta",
    "Vocês trabalham no sábado"
]

def executar_sistema():
    # Cabeçalho da tabela no terminal
    print(f"\n{'MENSAGEM':<50} | {'CATEGORIA':<12} | {'CONFIANÇA':<10}")
    print("-" * 80)

    for mensagem in mensagens_cliente:
        # Chamada do Classificador
        
        resposta_raw = classificar_mensagem(mensagem)
        
        # Parser JSON (Garantindo que o formato está correto)
        dados = parser_json(resposta_raw)
        
        if dados:
            # Validação contra lista permitida
            cat_ia = dados.get("categoria", "")
            cat_validada = validar_lista_permitida(cat_ia)
            
            # Fallback Seguro (Se cat_validada for None, retorna "Geral")
            categoria = aplicar_fallback(cat_validada)
            
            # Pegando o score de confiança (Upgrade do Classificador)
            confianca = dados.get("confianca", 0)
        else:
            # Caso o JSON venha quebrado por algum motivo de rede
            categoria = "Erro"
            confianca = 0

        # Exibição final dos resultados
        print(f"{mensagem:<50} | {categoria:<12} | {confianca:<10.2%}")

if __name__ == "__main__":
    executar_sistema()