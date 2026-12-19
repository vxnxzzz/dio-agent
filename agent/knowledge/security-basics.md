# Fundamentos de segurança da informação

## 1. Vulnerabilidade, ameaça e risco

**Vulnerabilidade** é uma fraqueza em um sistema, processo ou configuração que pode ser explorada ou causar um incidente.

**Ameaça** é uma circunstância ou agente capaz de causar dano a um ativo.

**Risco** representa a possibilidade de um evento prejudicial e suas consequências. Sua avaliação considera, entre outros fatores, a probabilidade e o impacto.

Esses conceitos não devem ser tratados como sinônimos. A existência de uma vulnerabilidade não significa, por si só, que um incidente ocorreu.

## 2. Tríade CIA

A segurança da informação costuma considerar três propriedades:

- **Confidencialidade:** acesso à informação somente por pessoas ou sistemas autorizados.
- **Integridade:** preservação da exatidão e da consistência das informações.
- **Disponibilidade:** acesso aos recursos e dados quando necessário.

Uma análise deve explicar qual dessas propriedades pode ser afetada.

## 3. Avaliação de severidade

A severidade deve ser justificada com base nas condições observadas. Considere:

- impacto técnico e operacional;
- facilidade e condições de exploração;
- exposição do componente;
- privilégios necessários;
- existência de controles compensatórios;
- alcance dos possíveis danos.

Não atribua uma classificação numérica sem explicar o critério utilizado. Se os dados forem insuficientes, registre a avaliação como preliminar.

## 4. SQL Injection

SQL Injection ocorre quando entradas não confiáveis influenciam a estrutura de uma consulta SQL. Um padrão de risco é concatenar diretamente valores digitados pelo usuário em uma instrução.

### Prevenção

- utilizar consultas parametrizadas;
- evitar construir instruções SQL por concatenação de entradas;
- aplicar privilégio mínimo à conta do banco;
- validar dados conforme o tipo e a finalidade esperados;
- não exibir detalhes internos do banco em mensagens de erro;
- revisar e testar as consultas em ambiente controlado.

A validação de entrada é uma camada complementar. Ela não substitui a parametrização.

## 5. Evidências

Uma conclusão técnica deve estar apoiada em evidências reproduzíveis, como:

- trecho de código analisado;
- configuração relevante;
- saída de teste efetivamente executado;
- versão do componente;
- data e condições do procedimento.

Não invente evidências nem apresente resultados esperados como resultados observados.

## 6. Princípios de análise responsável

1. Definir autorização e escopo antes dos testes.
2. Utilizar dados fictícios sempre que possível.
3. Evitar impacto em serviços e usuários.
4. Registrar limitações e incertezas.
5. Recomendar correções proporcionais ao risco.
6. Validar a correção após sua implementação.
