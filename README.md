# Memorando Técnico - Análise de viabilidade para um caso real

**Autor:** Rafael Toledo Fernandes de Souza

**Link para o memorando:** *https://github.com/rafsouza/P1-llm-softex-Public/blob/p1-avancado/MEMORANDO_TECNICO.md*

**Link para o vídeo:** https://youtu.be/IwnmywIVMoE

Este projeto apresenta um memorando técnico para recomendar onde a inteligência artificial pode ser usada, considerando atividades indicadas por uma instituição de ensino que recebe milhares de mensagens mensais de seus estudantes. 
O projeto está dividido em três níveis, marcados com tags no GitHub, seguindo a orientação de entrega incremental:
* **Nível básico:** Decomposição do problema e análise inicial.
* **Nível intermediário:** Criação de prompts, critérios e testes.
* **Nível avançado:** Consolidação da análise, análise de riscos e possível implementação. 

## Resumo do caso:

 Uma instituição de ensino recebe um grande volume de mensagens de estudantes tem a intenção de implementar o uso de IA em algumas de suas atividades, e solicitou uma análise técnica para estudar a viabilidade.

## Objetivo do projeto:

Apresentar um memorando técnico para recomendar o uso de IA ou não para as atividades apresentadas pela instituição de ensino, apresentando uma análise completa com aprofundamento e criação de pilotos.

## Estrutura de arquivos

```text
event-extractor/
├── .env                    
├── .env.example            
├── .gitignore                      
├── MEMORANDO_TECNICO.md            
├── README.md 
└── srcipts/
    ├── piloto_classificacao.py         (Classificação de mensagens por assunto)
    ├── piloto_prioridade.py            (Classificação de prioridades)
    └── piloto_rascunho.py              (Geração de Rascunho de Resposta)
```

## Instrução para reprodução dos testes

Copie o arquivo **.env.example** e renomeie para **.env**. Depois, insira no arquivo .env a chave da LLM Gemini 
```text
LLM_API_KEY=insira_sua_chave_de_api_aqui
```
Instale os pacotes **google-genai** e **python-dotenv**. Exemplo em um sistema linux, usando um terminal:

```text
pip install google-genai python-dotenv
```

Execute os testes desejados em um terminal, com os comandos:
```text
python3 scripts/piloto_classificacao.py
python3 scripts/piloto_prioridade.py
python3 scripts/piloto_rascunho.py
```

<!-- ferramentas utilizadas  -->
