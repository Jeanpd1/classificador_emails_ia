#Bibliotecas
import os
import json
from flask import Flask, request, render_template, jsonify
import google.generativeai as genai
import pypdf
from dotenv import load_dotenv

# Configurações
load_dotenv()
app = Flask(__name__)

genai.configure(api_key=os.getenv("GEMINI_API_KEY")) # Configura o Gemini com a chave do arquivo

# Funções
def ler_pdf(arquivo):
    """
    Extrai texto de PDF, caso seja enviado.
    """
    leitor = pypdf.PdfReader(arquivo)
    texto = ""
    for pagina in leitor.pages:
        texto += pagina.extract_text() or ""
    return texto

def limpar_texto_nlp(texto):
    """
    Remove pontuação e palavras curtas.
    """
    # Remove caracteres que não são letras ou números
    texto_limpo = "".join([c if c.isalnum() or c.isspace() else " " for c in texto])
    # Separa em palavras e remove as muito curtas
    palavras = texto_limpo.lower().split()
    palavras_importantes = [p for p in palavras if len(p) > 3]
    return " ".join(palavras_importantes)

# Rotas do Site
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analisar', methods=['POST'])
def analisar():
    try:
        # Pega o texto (do arquivo ou do campo de texto)
        texto_entrada = ""
        arquivo = request.files.get('arquivo')
        texto_form = request.form.get('texto')

        if arquivo and arquivo.filename.endswith('.pdf'):
            texto_entrada = ler_pdf(arquivo)
        elif texto_form:
            texto_entrada = texto_form
        else:
            return jsonify({"erro": "Nenhum conteúdo enviado"})

        _ = limpar_texto_nlp(texto_entrada) # Processamento NLP
        
        # Configura o Gemini
        model = genai.GenerativeModel('models/gemini-flash-latest')
        
        # Foi pedido para o próprio Gemini para criar o melhor prompt possível 
        prompt = f"""
Você é uma API que processa emails e retorna dados estruturados.
Sua tarefa é analisar o email abaixo e gerar um JSON de classificação e resposta.

EMAIL DE ENTRADA:
"{texto_entrada}"

DIRETRIZES:
1. Analise o remetente (se visível), o tom e a urgência.
2. Classifique como "Produtivo" se exigir ação de trabalho, decisão ou for informativo crucial. Caso contrário, "Improdutivo".
3. Gere uma resposta sugerida que adote um tom corporativo cordial, mas conciso. A resposta deve endereçar especificamente o ponto principal do email.

FORMATO DE SAÍDA:
Retorne estritamente um JSON cru (raw string), sem formatação Markdown, sem explicações adicionais.

SCHEMA DO JSON:
{{
    "classificacao": "string (Produtivo | Improdutivo)",
    "resposta_sugerida": "string (Resposta em pt-BR)"
}}
"""

        response = model.generate_content(prompt) # Envia para o emini
        
        # Limpa a resposta (remove aspas de código json se houver)
        texto_limpo = response.text.replace("```json", "").replace("```", "")
        dados = json.loads(texto_limpo)

        return jsonify(dados)

    except Exception as e:
        return jsonify({"erro": str(e)})

# Main
if __name__ == '__main__':
    app.run(debug=True)