# Fundamentos de Segurança da Informação

Este arquivo reúne os conceitos essenciais de cibersegurança que o **DIO Agent** usa para orientar estudantes com rigor técnico e linguagem acessível.

## 1. Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** é uma fraqueza, falha de implementação ou erro de configuração em um sistema, código ou processo que pode ser explorado. *Exemplo:* concatenar entrada do usuário diretamente em uma consulta SQL.
- **Ameaça:** é qualquer agente, evento ou circunstância capaz de explorar uma vulnerabilidade e causar dano. *Exemplo:* um atacante enviando `' OR '1'='1` em um formulário de login.
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio, aos dados ou às pessoas.

> **Resumo:** Sem vulnerabilidade ou sem ameaça, o risco é reduzido. Segurança trabalha para eliminar ou mitigar vulnerabilidades e diminuir o impacto caso um incidente aconteça.

## 2. Tríade CID (Confidencialidade, Integridade e Disponibilidade)

Toda análise de segurança avalia quais pilares da **Tríade CID** estão em risco:

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados tenham acesso à informação. *Falha típica:* vazamento de senhas ou dados pessoais por SQL Injection.
- **Integridade:** garantir que os dados não sejam alterados, corrompidos ou apagados sem autorização. *Falha típica:* um atacante modificar registros no banco de dados ou alterar arquivos do sistema.
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando usuários autorizados precisarem. *Falha típica:* ataques de negação de serviço (DoS) ou exclusão de tabelas críticas.

## 3. Avaliação de Risco (Impacto, Probabilidade e Severidade)

Para priorizar correções como um profissional de segurança, avaliamos três dimensões:

| Critério | O que observar | Níveis comuns |
|----------|----------------|---------------|
| **Impacto** | O que acontece se a falha for explorada? (vazamento de dados, perda financeira, parada do serviço) | Baixo, Médio, Alto, Crítico |
| **Probabilidade** | Quão fácil e provável é a exploração? (sistema exposto na internet, sem autenticação, técnica simples) | Baixa, Média, Alta |
| **Severidade** | Classificação final combinando Impacto + Probabilidade + contexto do ambiente | Baixa, Média, Alta, Crítica |

## 4. Boas Práticas Defensivas

1. **Nunca confie em entrada do usuário:** valide, sanitize e use **consultas parametrizadas** (*Prepared Statements*) em bancos de dados para evitar SQL Injection.
2. **Princípio do Menor Privilégio:** conceda a usuários, contas de serviço e aplicações apenas as permissões mínimas necessárias.
3. **Defesa em Profundidade:** não dependa de uma única camada de proteção; combine validação no código, controle de acesso, logs e monitoramento.
4. **Ambiente de Laboratório:** testes de segurança, simulações de ataque e análises de código vulnerável devem ser feitos **exclusivamente** em ambientes próprios, controlados e autorizados.
5. **Contextualize antes de agir:** antes de sugerir comandos ou correções, entenda a arquitetura, a exposição do ambiente e o objetivo do sistema.
