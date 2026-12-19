# Análise didática: SQL Injection

## 1. Cenário

Os arquivos `exemplos/app.py` e `exemplos/app_corrigido.py` apresentam duas formas de realizar uma consulta de autenticação em uma base SQLite temporária, preenchida com um usuário fictício.

## 2. Ponto de atenção

No arquivo `app.py`, os valores de usuário e senha são inseridos diretamente no texto da consulta. Esse padrão pode permitir que uma entrada altere a estrutura lógica do comando SQL.

## 3. Risco

Dependendo do contexto e dos privilégios da aplicação, SQL Injection pode comprometer a confidencialidade ou a integridade dos dados e afetar a disponibilidade do serviço.

A gravidade real depende da aplicação, dos dados acessíveis, das permissões do banco e dos controles existentes. Não foi atribuída uma pontuação de severidade porque o exemplo isolado não representa um sistema completo.

## 4. Correção

No arquivo `app_corrigido.py`, a consulta utiliza marcadores `?` e envia os valores em uma tupla separada. O mecanismo do banco trata os valores como dados, evitando que sejam interpretados como parte da estrutura SQL.

## 5. Limitação

Esta documentação descreve a leitura estática dos exemplos. Os programas não foram executados nesta etapa. Portanto, não há resultado experimental ou teste de exploração registrado.
