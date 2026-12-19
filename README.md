# DIO Agent — Análise de Vulnerabilidades

**Projeto de estudo em cibersegurança**  
**Tema:** especialização de um agente com uma skill de análise de vulnerabilidades  
**Ambiente proposto:** Hermes, VS Code e DIO Agent

## 1. Apresentação

Este repositório apresenta uma proposta de especialização do DIO Agent para apoiar o estudo e a análise de vulnerabilidades de segurança. A especialização foi organizada em arquivos de conhecimento, instruções de comportamento e uma skill dedicada à análise de vulnerabilidades.

A proposta é orientar o agente para que ele compreenda o contexto antes de sugerir qualquer ação, identifique possíveis riscos, explique o impacto de uma falha e apresente medidas de correção. O agente deve atuar como apoio ao aprendizado, sem substituir a validação técnica realizada em um ambiente controlado.

O conteúdo foi elaborado a partir das orientações da atividade. Como não há acesso a um computador neste momento, os arquivos foram preparados para publicação e análise posterior. **Os exemplos de código não foram executados nesta etapa e não são apresentados como testes concluídos.**

## 2. Objetivos

### 2.1 Objetivo geral

Criar uma especialização para o DIO Agent que o oriente a analisar vulnerabilidades de forma estruturada, educativa e responsável.

### 2.2 Objetivos específicos

- Criar uma skill com critérios para análise de vulnerabilidades;
- organizar conceitos essenciais de segurança em um arquivo de conhecimento;
- definir uma persona com comportamento consultivo e didático;
- orientar o agente a solicitar informações de contexto antes de recomendar ações;
- apresentar um exemplo local de SQL Injection e sua correção por meio de consultas parametrizadas;
- documentar limitações e etapas de validação que deverão ser realizadas posteriormente.

## 3. Organização do repositório

```text
dio-agent-analise-vulnerabilidades/
├── README.md
├── AGENTS.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── skills/
│   └── vulnerability-analysis/
│       └── SKILL.md
├── exemplos/
│   ├── app.py
│   └── app_corrigido.py
└── documentacao/
    ├── metodologia.md
    ├── analise-sql-injection.md
    └── validacao-pendente.md
```

## 4. Especialização proposta

A especialização foi dividida em três partes complementares:

1. **Skill:** define o procedimento que o agente deve seguir durante uma análise;
2. **Conhecimento:** reúne conceitos de vulnerabilidade, ameaça, risco, impacto e boas práticas;
3. **Persona:** estabelece a forma de comunicação e os limites de atuação do agente.

O arquivo `AGENTS.md` orienta o agente sobre a localização e o uso desses materiais.

## 5. Exemplo estudado: SQL Injection

SQL Injection é uma vulnerabilidade que pode ocorrer quando dados fornecidos pelo usuário são incorporados diretamente a uma instrução SQL. Se a aplicação não separar os dados da estrutura da consulta, uma entrada manipulada pode alterar a lógica da instrução.

Neste repositório há dois exemplos didáticos, destinados exclusivamente a um ambiente local e controlado:

- `exemplos/app.py`: demonstra uma consulta construída por concatenação de texto;
- `exemplos/app_corrigido.py`: demonstra a utilização de parâmetros na consulta.

Os exemplos utilizam uma base SQLite temporária, com dados fictícios. Não há conexão com serviços externos, dados reais ou sistemas de terceiros.

### 5.1 Correção recomendada

A principal correção demonstrada é utilizar consultas parametrizadas. Dessa maneira, os valores informados são tratados como dados, e não como parte da estrutura SQL.

Também é importante aplicar validação de entradas, privilégios mínimos no banco de dados, tratamento adequado de erros e revisão das consultas utilizadas pela aplicação.

## 6. Como utilizar os arquivos com o DIO Agent

Quando houver acesso ao ambiente de desenvolvimento, a estrutura poderá ser adicionada ao repositório utilizado pelo DIO Agent no Hermes, conforme a documentação e o README do projeto-base.

O agente deverá consultar:

- `AGENTS.md`, para conhecer a organização e as instruções;
- `agent/persona.md`, para seguir o comportamento definido;
- `agent/knowledge/security-basics.md`, para consultar os conceitos;
- `skills/vulnerability-analysis/SKILL.md`, para conduzir a análise.

Não foram presumidos comandos de instalação ou caminhos internos específicos do Hermes. Eles deverão ser confirmados na documentação da versão utilizada.

## 7. Metodologia de análise

A análise proposta segue uma sequência:

1. compreender o objetivo e o contexto da aplicação;
2. confirmar autorização, escopo e ambiente de teste;
3. identificar entradas, componentes e possíveis pontos vulneráveis;
4. descrever a falha e as condições necessárias para sua ocorrência;
5. avaliar impacto, probabilidade e severidade;
6. recomendar uma correção proporcional ao risco;
7. definir como a correção poderá ser validada;
8. registrar evidências reais, limitações e conclusões.

O agente não deve afirmar que uma vulnerabilidade foi confirmada sem evidências suficientes.

## 8. Situação atual e limitações

A estrutura documental e os exemplos foram preparados para compor o repositório. Entretanto, como o desenvolvimento foi realizado sem acesso a um computador, não foi possível:

- instalar ou configurar o Hermes;
- integrar os arquivos ao DIO Agent em execução;
- executar os exemplos Python;
- verificar o comportamento da skill em uma conversa real;
- realizar testes antes e depois da correção.

Por esse motivo, não há capturas de tela, logs ou resultados experimentais neste repositório. Essas evidências deverão ser adicionadas somente depois da execução real dos procedimentos.

## 9. Etapas de validação futura

Quando houver acesso a um computador, recomenda-se:

1. consultar a documentação atual do Hermes e do DIO Agent;
2. integrar os arquivos à estrutura indicada pelo projeto-base;
3. executar os exemplos em ambiente local e isolado;
4. solicitar ao agente uma análise do exemplo vulnerável;
5. aplicar a correção e repetir a análise;
6. registrar as respostas, os comandos utilizados e os resultados observados;
7. atualizar este README com evidências verificadas, sem substituir resultados reais por suposições.

Consulte `documentacao/validacao-pendente.md` para o roteiro de registro.

## 10. Considerações finais

O projeto demonstra como arquivos de instrução, conhecimento e definição de comportamento podem orientar um agente de IA em uma tarefa específica de cibersegurança. A proposta prioriza análise contextual, explicação dos riscos e orientação de correções, mantendo a validação técnica como uma etapa necessária.

A especialização estará efetivamente validada quando for integrada ao ambiente indicado e seus comportamentos forem verificados por meio de testes documentados.

## 11. Referências

DIO. **DIO Agent: repositório-base**. GitHub. Disponível em: <https://github.com/digitalinnovationone/dio-agent>. Acesso em: 19 dez. 2026.

OWASP FOUNDATION. **SQL Injection**. OWASP Cheat Sheet Series. Disponível em: <https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html>. Acesso em: 19 dez. 2026.

PYTHON SOFTWARE FOUNDATION. **sqlite3 — DB-API 2.0 interface for SQLite databases**. Python Documentation. Disponível em: <https://docs.python.org/3/library/sqlite3.html>. Acesso em: 19 dez. 2026.
