# MEMORANDO_TECNICO
**Para**: Instituto Hardware BR - Softex

**De**: Rafael Toledo Fenandes de Souza

**Data**: 26/12/2026

**Assunto**: Análise de viabilidade para um caso real



## Resumo Executivo

O uso de inteligência artificial (IA) no fluxo de atendimento de uma instituição pode ajudar solucionar situaçoes de sobrecarga da equipe e proporcionar redução no tempo de atendimento. Entretanto, deve-se atentar que este uso seja feito com cautela, pois determinadas situações e atividades podem envolver riscos, e por este motivo, devem ser supervisionadas ou feitas integralmente por humanos.  

Dada as atividades que a instituição pretende implementar, informo que algumas das atividades são apropriadas para serem resolvidas total ou parcialemte com inteligência artificial, enquanto outras não são. 
* Produzir um rascunho de resposta e classificar mensagens por assunto podem ser implementada com o uso integral de inteligência artificial; 
* Identificar a prioridade da solicitação pode ser implementada com supervisão humana, pois as mensagens podem ser pré-classificadas usando a inteligência artificial, enquanto que a decisão final exige supervisão humana para evitar erros; 
* Encaminhar a mensagem ao setor responsável e enviar automaticamente respostas consideradas simples podem ser implementada através de código simples, sem necessidade da inteligência artificial.
* Apoiar decisões sobre revisão de nota, concessão de benefício financeiro ou aplicação de medidas acadêmicas não são apropriadas para serem resolvidas com inteligência artificial, pois se tratam de decisões de alto impacto; 

Um piloto é recomendado para a atividade de classificação de mensagens por assunto, de forma pequena e controlada.


## Análise das funcionalidades

Agumas das funcionalidades mencianadas serão analisadas com mais profundidade:



### Classificar mensagens por assunto
* Objetivo: Identificar de forma automática o tema principal da mensagem recebida. 

* Entrada: Título e corpo da mensagem, em forma textual.

* Resultado esperado: Um rótulo com a identificação da mensagem. 

* Possível uso de IA: Uso de uma LLM com prompt estruturado para reconhecimento e classificação das mensagens.

* Alternativa mais simples: Uso de um formulário contendo os assuntos pré-selecionados, com seleção obrigatória pelo aluno.

* Principais riscos: Mensagens ambíguas, com múltiplos temas e com dados sensíveis inseridos pelo aluno.

* Recomendação: Uso de IA.


### Identificar a prioridade da solicitação

* Objetivo: Avaliar o grau de urgência da mensagem (Alta, Média, Baixa).

* Entrada: Título e corpo da mensagem, em forma textual.

* Resultado esperado: Um rótulo indicando a urgência da mensagem. 

* Possível uso de IA: Uso de uma LLM com prompt estruturado para analisar a mensagem e identificar sua urgência. 

* Alternativa mais simples: Uso de um formulário com um campo prioridade, com seleção obrigatória pelo aluno.

* Principais riscos: Classificação incorreta das mensagens, mensagens com múltiplos graus de urgência e mensagens com dados sensíveis inseridos pelo aluno.

* Recomendação: Uso de IA com revisão humana.



### Encaminhar a mensagem ao setor responsável

* Objetivo: Enviar a mensagem para o setor de destino.

* Entrada: Campo ou rótulo com indicação do destinatário.

* Resultado esperado: Mensagens corretamente enviadas ao setor responsável.

* Possível uso de IA: Uso de uma LLM para decidir qual setor recebe a mensagem. 

* Alternativa mais simples: Código simples para direcionar as mensagens.

* Principais riscos: Mensagens entregues ao setor incorreto.

* Recomendação: Uso de solução não baseada em IA.


## Prompts protótipos

### Prompt de classificação de mensagens por assunto - Versão 1.0

**Objetivo:** Realizar a classificação do assunto principal de uma mensagem recebida no atendimento estudantil.

**Estrutura:** Composta por quatro blocos essenciais: Contexto (papel e ambiente), Tarefa (o que deve ser feito), Instruções (categorias permitidas e regras básicas) e Formato esperado (saída estruturada em JSON).

```text
[CONTEXTO]
Você é um assistente de triagem de uma instituição de ensino digital. Sua função é ajudar a equipe de atendimento a organizar mensagens enviadas por estudantes.

[TAREFA]
Leia a mensagem do estudante abaixo, e classifique o assunto principal da solicitação.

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
{{mensagem_estudante}}
```

Um piloto, contendo três exemplos fictícios, está disponível no arquivo scripts/piloto_classificacao.py do repositório.


**Resultado observado:**

Na execução do piloto com os três casos fictícios, foram obtidos os seguintes resultados:

| Caso | Mensagem de entrada | Saída do modelo | 
| :--- | :--- | :--- |
| 01 | Olá, minha prova de Algoritmos começa em 20 minutos e o AVA está dando erro 500 quando tento fazer login. Preciso de ajuda urgente! | {   "assunto": "Acesso ao Ambiente Virtual",  "justificativa": "O estudante relata problemas técnicos (erro 500) ao tentar fazer login no AVA para realizar uma prova." } |
| 02 | Oi, tudo bem? Gostaria de saber qual é a data limite para solicitar o trancamento de disciplina neste semestre. | { "assunto": "Calendário Acadêmico", "justificativa": "O estudante está perguntando sobre o prazo e a data limite de um procedimento semestral, o que se refere às datas do calendário acadêmico." }
| 03 | Paguei o boleto da mensalidade ontem mas ainda consta em aberto, e por causa disso não consigo emitir meu histórico escolar. Além disso, acho que minha nota de Cálculo foi lançada errada. | { "assunto": "Pagamentos", "justificativa": "O problema central e ponto de partida do contato é a compensação do boleto da mensalidade que ainda consta em aberto no sistema." } |


Em cenários diretos e bem escritos, o prompt consegue extrair corretamente o assunto em formato JSON válido.


**Limitação remanescente:** O prompt ainda não possui regra de recusa para mensagens ambíguas ou fora de escopo, não trata mensagens com múltiplos assuntos simultâneos e não inclui instruções contra prompt injection ou exposição de dados sensíveis na justificativa. 


## Recomendação por funcionalidade

### Usar IA
* Produzir um rascunho de resposta 
* Classificar mensagens por assunto


### Usar IA com revisão humana
* Identificar a prioridade da solicitação


### Usar solução não baseada em IA
* Encaminhar a mensagem ao setor responsável 
* Enviar automaticamente respostas consideradas simples


### Não implementar nas condições atuais. 
* Apoiar decisões sobre revisão de nota, concessão de benefício financeiro ou aplicação de medidas acadêmicas


## Evolução por nível

### Nível Básico:  

Diagnóstico técnico inicial do problema: Mapeamento de três funcionalidades propostas; recomendação das funcionalidades; construção de um prompt protótipo para classificação de assunto; realização de testes com o piloto com casos fictícios.
