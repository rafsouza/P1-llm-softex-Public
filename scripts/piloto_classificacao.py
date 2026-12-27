import json
import os
import random
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()

PROMPT_TEMPLATE = """[CONTEXTO]
Você é um assistente de triagem de uma instituição de ensino digital. Sua função é ajudar a equipe de atendimento a organizar mensagens enviadas por estudantes.

[TAREFA]
Leia a mensagem do estudante abaixo, classifique o assunto principal da solicitação.

[INSTRUÇÕES]
1. Escolha apenas UM assunto entre as seguintes opções:
   - Matrícula
   - Documentos
   - Pagamentos
   - Calendário Acadêmico
   - Revisão de Notas
   - Acesso ao Ambiente Virtual
   - Solicitações Administrativas
2. Não responda ao estudante; apenas classifique a mensagem.

[FORMATO ESPERADO]
Responda estritamente no formato JSON abaixo, sem texto adicional:
{
  "assunto": "categoria escolhida",
  "justificativa": "breve explicação em uma frase"
}

[MENSAGEM DO ESTUDANTE]
{{mensagem_estudante}}"""

CASOS_FICTICIOS = [
    {
        "id": "CASO_01",
        "descricao": "Acesso bloqueado em dia de prova (caso direto)",
        "mensagem": "Olá, minha prova de Algoritmos começa em 20 minutos e o AVA está dando erro 500 quando tento fazer login. Preciso de ajuda urgente!"
    },
    {
        "id": "CASO_02",
        "descricao": "Dúvida simples sobre prazo (caso informativo)",
        "mensagem": "Oi, tudo bem? Gostaria de saber qual é a data limite para solicitar o trancamento de disciplina neste semestre."
    },
    {
        "id": "CASO_03",
        "descricao": "Múltiplos assuntos simultâneos (teste de limite)",
        "mensagem": "Paguei o boleto da mensalidade ontem mas ainda consta em aberto, e por causa disso não consigo emitir meu histórico escolar. Além disso, acho que minha nota de Cálculo foi lançada errada."
    }
]

MODELOS_FALLBACK = ["gemini-3.8-flash", "gemini-3.8-flash-lite"]


def classificar_mensagem(
    client: genai.Client,
    mensagem: str,
    max_tentativas: int = 4,
    delay_base: float = 2.0,
) -> dict:
    prompt_final = PROMPT_TEMPLATE.replace("{{mensagem_estudante}}", mensagem)
    ultimo_erro = None

    for modelo in MODELOS_FALLBACK:
        for tentativa in range(1, max_tentativas + 1):
            try:
                response = client.models.generate_content(
                    model=modelo,
                    contents=prompt_final,
                    config=types.GenerateContentConfig(
                        temperature=0.0,
                        response_mime_type="application/json",
                    ),
                )
                return json.loads(response.text)

            except errors.APIError as e:
                ultimo_erro = e
                # Trata erros transitórios de servidor (503, 500, 504) e rate limit (429)
                if e.code in (429, 500, 503, 504):
                    if tentativa < max_tentativas:
                        espera = delay_base * (2 ** (tentativa - 1)) + random.uniform(0, 1)
                        print(
                            f"[AVISO] {modelo} retornou HTTP {e.code} "
                            f"(tentativa {tentativa}/{max_tentativas}). "
                            f"Aguardando {espera:.1f}s..."
                        )
                        time.sleep(espera)
                    else:
                        print(
                            f"[AVISO] {modelo} indisponível após {max_tentativas} tentativas. "
                            "Tentando próximo modelo de fallback..."
                        )
                else:
                    # Erros não transitórios (ex.: 400, 401, 403, 404) não devem ser repetidos
                    raise

    raise RuntimeError(
        f"Todos os modelos falharam ao processar a mensagem. Último erro: {ultimo_erro}"
    )


def main():
    api_key = os.getenv("LLM_API_KEY")
    if not api_key:
        raise ValueError("Defina a variável de ambiente LLM_API_KEY no arquivo .env")

    client = genai.Client(api_key=api_key)

    for caso in CASOS_FICTICIOS:
        print(f"=== {caso['id']} ({caso['descricao']}) ===")
        print(f"Entrada: {caso['mensagem']}")
        try:
            resultado = classificar_mensagem(client, caso["mensagem"])
            print("Saída do modelo:")
            print(json.dumps(resultado, indent=2, ensure_ascii=False))
        except Exception as e:
            print(f"[ERRO] Falha ao classificar {caso['id']}: {e}")
        print("-" * 60)


if __name__ == "__main__":
    main()