import os
import PyPDF2

def ler_pdf(caminho):
    texto = ""
    try:
        with open(caminho, "rb") as f:
            leitor = PyPDF2.PdfReader(f)
            for pagina in leitor.pages:
                extraido = pagina.extract_text()
                if extraido:
                    texto += extraido + "\n"
    except Exception as e:
        print(f"Erro ao ler PDF {caminho}: {e}")
    return texto

def load_conhecimento():
    pasta = "conhecimento"
    if not os.path.exists(pasta):
        print(f"❌ Erro: Pasta '{pasta}' não encontrada.")
        return ""

    conteudo_total = []
    
    for nome_arquivo in os.listdir(pasta):
        caminho_completo = os.path.join(pasta, nome_arquivo)
        
        # Lógica para TXT
        if nome_arquivo.endswith(".txt"):
            with open(caminho_completo, "r", encoding="utf-8") as f:
                conteudo_total.append(f.read())
        
        # Lógica para PDF
        elif nome_arquivo.endswith(".pdf"):
            print(f"📄 Extraindo texto do PDF: {nome_arquivo}")
            conteudo_total.append(ler_pdf(caminho_completo))

    return "\n\n".join(conteudo_total)