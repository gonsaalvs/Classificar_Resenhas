import json
from openai import OpenAI

with open("Resenhas_App_ChatGPT.txt", "r", encoding="utf-8") as arquivo:
    lista_resenhas = arquivo.read().splitlines()

client_openai = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

MODELO = "google/gemma-4-e2b"

schema = {
    "type": "object",
    "properties": {
        "usuario": {"type": "string"},
        "resenha_traduzida": {"type": "string"},
        "avaliacao": {"type": "string", "enum": ["positiva", "negativa", "neutra"]},
    },
    "required": ["usuario", "resenha_traduzida", "avaliacao"],
    "additionalProperties": False,
}

PROMPT_SISTEMA = (
    "Você analisa resenhas de clientes. Cada resenha chega neste formato:\n"
    "NÚMERO$NOME$TEXTO DA RESENHA\n"
    "Exemplo: 537857340$Kavya Kavya$Great app\n"
    "O NÚMERO é um código interno e deve ser ignorado. "
    "O NOME é todo o texto entre o primeiro e o segundo cifrão ($). "
    "O texto da resenha começa logo depois do segundo cifrão.\n\n"
    "Retorne um JSON com:\n"
    "- usuario: somente o NOME, copiado exatamente como está, "
    "sem o número, sem cifrões e sem espaços nas pontas. "
    "Exemplos: '53409593$Safoan Riyad$J'aimais...' -> 'Safoan Riyad'; "
    "'890535$Rayyan R$Anytime...' -> 'Rayyan R'. "
    "Nunca inclua '$' nem o número no valor.\n"
    "- resenha_traduzida: o TEXTO da resenha traduzido para português do Brasil "
    "(se já estiver em português, repita-o). Não inclua o número, o nome nem os cifrões.\n"
    "- avaliacao: exatamente uma destas opções: 'positiva', 'negativa' ou 'neutra', "
    "conforme o sentimento geral da resenha.\n\n"
    "Responda somente com o JSON, sem blocos de código e sem texto extra."
)

def analisar(resenha: str) -> dict:
    resposta = client_openai.chat.completions.create(   
        model=MODELO,
        temperature=0,
        messages=[
            {"role": "system", "content": PROMPT_SISTEMA},
            {"role": "user", "content": resenha},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {"name": "analise_resenha", "strict": True, "schema": schema},
        },
    )
    dados = json.loads(resposta.choices[0].message.content)
    return {
        "usuario": dados["usuario"],
        "resenha_original": resenha,
        "resenha_traduzida": dados["resenha_traduzida"],
        "avaliacao": dados["avaliacao"],
    }

resultados = []
for i, resenha in enumerate(lista_resenhas, start=1):
    try:
        resultados.append(analisar(resenha))
        print(f"[{i}/{len(lista_resenhas)}] ok")
    except Exception as e:
        print(f"[{i}/{len(lista_resenhas)}] erro: {e}")

with open("resultado.json", "w", encoding="utf-8") as f:
    json.dump(resultados, f, ensure_ascii=False, indent=2)

print(f"\nPronto! {len(resultados)} resenhas salvas em resultado.json")

def resumir(resultados: list, separador: str = "\n---\n"):
    contagem = {"positiva": 0, "negativa": 0, "neutra": 0}
    partes = []

    for item in resultados:
        contagem[item["avaliacao"]] += 1

        partes.append(
            f"Usuário: {item['usuario']}\n"
            f"Resenha: {item['resenha_traduzida']}\n"
            f"Avaliação: {item['avaliacao']}"
        )

    texto_unido = separador.join(partes)
    return contagem, texto_unido

contagem, texto_unido = resumir(resultados)

print(contagem)
# {'positiva': 12, 'negativa': 5, 'neutra': 3}

print(texto_unido)