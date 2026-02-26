import time
from classifier import classificar_mensagem
from validator import parser_json, tratar_erro_json, validar_lista_permitida, aplicar_fallback

# 1. Base de dados completa
MENSAGENS_TESTE = [
    "Quero contratar o plano premium",
    "O sistema está com erro",
    "Quero cancelar minha assinatura",
    "Quero falar com um atendente",
    "Preciso de ajuda com meu pagamento",
    "Gostaria de atualizar minhas informações de conta",
    "Vocês trabalham no sábado"
]

TEMPERATURAS = [0.1, 0.7, 1.5]
REPETICOES = 10 

def rodar_testes_completos():
    relatorio_final = []
    # Estrutura para armazenar cada resposta individual por frase e temperatura
    detalhamento = {msg: {temp: [] for temp in TEMPERATURAS} for msg in MENSAGENS_TESTE}
    
    total_por_temp = len(MENSAGENS_TESTE) * REPETICOES
    
    print(f"🚀 Iniciando Teste Completo ({len(MENSAGENS_TESTE)} frases x {REPETICOES} repetições)")
    print(f"Total de chamadas à API: {total_por_temp * len(TEMPERATURAS)}")
    print("-" * 70)

    for temp in TEMPERATURAS:
        jsons_validos = 0
        categorias_corretas = 0
        distribuicao_total = []

        print(f"🌡️  Testando Temperatura {temp}...", end="", flush=True)

        for mensagem in MENSAGENS_TESTE:
            for i in range(REPETICOES):
                resposta_raw = classificar_mensagem(mensagem, temperature=temp)
                dados = parser_json(resposta_raw)
                
                resultado_final = ""
                
                if tratar_erro_json(dados):
                    jsons_validos += 1
                    cat_ia = dados.get("categoria", "")
                    cat_valida = validar_lista_permitida(cat_ia)
                    
                    if cat_valida:
                        categorias_corretas += 1
                        resultado_final = cat_valida
                    else:
                        resultado_final = aplicar_fallback(None) + " (Fallback)"
                else:
                    resultado_final = "ERRO_JSON"
                
                # Guarda o resultado específico desta execução no log detalhado
                detalhamento[mensagem][temp].append(resultado_final)
                distribuicao_total.append(resultado_final)
                
                time.sleep(0.4)

        print(" OK!")

        relatorio_final.append({
            "temp": temp,
            "json_rate": f"{jsons_validos}/{total_por_temp}",
            "cat_rate": f"{categorias_corretas}/{total_por_temp}",
            "resumo": ", ".join(list(set(distribuicao_total)))
        })

    exibir_tabela_final(relatorio_final)
    exibir_log_detalhado(detalhamento)

def exibir_tabela_final(relatorio):
    print("\n" + "="*80)
    print("📊 RELATÓRIO DE TESTE COMPLETO (RESUMO)")
    print("="*80 + "\n")
    print("| Temperatura | JSON Válido | Categoria Permitida | Categorias Identificadas |")
    print("| :--- | :--- | :--- | :--- |")
    for r in relatorio:
        print(f"| {r['temp']} | {r['json_rate']} | {r['cat_rate']} | {r['resumo']} |")

def exibir_log_detalhado(detalhamento):
    print("\n" + "="*80)
    print("🔍 LOG DE EXECUÇÃO DETALHADO (RESPOSTA POR FRASE)")
    print("="*80)
    
    for mensagem, temps in detalhamento.items():
        print(f"\n📝 Frase: '{mensagem}'")
        print("-" * 80)
        for temp, resultados in temps.items():
            # Mostra as 10 execuções em linha para comparar a variação
            print(f"Temp {temp:<3} | {' | '.join(resultados)}")

if __name__ == "__main__":
    rodar_testes_completos()