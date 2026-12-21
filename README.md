# DIO Agent: Especializacao em Ciberseguranca (GuardiAI)

Documentacao pratica da evolucao do **DIO Agent** para atuar como um mentor de ciberseguranca (AppSec) usando o **Hermes** no terminal do VS Code. Aqui nenhum modelo e treinado do zero: toda a especializacao acontece via arquivos de conhecimento, persona e *skills* em Markdown.

> [!NOTE]
> Este repositorio esta dividido em duas partes para facilitar o entendimento:
> - **Parte da Aula:** configuracao do ambiente com Hermes, criacao do codigo vulneravel (`app.py`) e teste inicial de analise AppSec.
> - **Minha Parte:** evolucao do agente com novas *skills*, base de conhecimento de seguranca, ajustes na persona, formato padronizado de risco e organizacao dos *scripts* de laboratorio.

---

## Parte da Aula

### 1. Baixando o Hermes

Primeiro, acesse o site oficial do Hermes: [hermes-agent.nousresearch.com/docs](https://hermes-agent.nousresearch.com/docs).

![Pagina de documentacao do Hermes Agent](images/01-hermes-docs.png)

> [!TIP]
> Se a URL direta da documentacao nao abrir de primeira, entre na pagina oficial do Hermes e desca ate clicar em **"View Docs"**.

---

### 2. Clonando o Projeto da DIO

Clone o repositorio base da DIO no seu terminal:

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

![Repositorio base dio-agent no GitHub](images/02-github-clone-dio-agent.png)

Depois disso, abra a pasta do projeto no **VS Code** e abra o terminal integrado.

---

### 3. Instalando o Hermes no Projeto

No terminal do VS Code, clique na seta ao lado do `+` para escolher o perfil do terminal:

![Menu de selecao de terminal no VS Code](images/03-vscode-terminal-menu.png)

Escolha **PowerShell**:

![Selecionando PowerShell no VS Code](images/04-vscode-powershell.png)

Com o PowerShell aberto **dentro da pasta do projeto (`dio-agent`)**, rode o comando de instalacao do Hermes:

```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

![Instalacao do Hermes Agent via PowerShell](images/05-hermes-install-ps1.png)

> [!IMPORTANT]
> Sempre abra o terminal **dentro da pasta raiz do projeto** (onde fica o arquivo `AGENTS.md`). Se voce rodar o Hermes em outra pasta, ele nao vai encontrar as instrucoes, a persona nem as *skills* do agente.

---

### 4. Criando o Codigo Vulneravel (`app.py`)

Para testar a analise de seguranca do agente, criamos um arquivo `app.py` dentro de `agent/knowledge/` com uma funcao de login propositalmente vulneravel a **SQL Injection**:

![Criando o arquivo app.py no VS Code](images/06-criar-app-py.png)

> [!WARNING]
> Este codigo e **intencionalmente vulneravel** e serve apenas para testes em ambiente de laboratorio. Nunca use concatenacao direta de entrada do usuario em consultas SQL em sistemas reais.

> Script vulneravel organizado na pasta de testes: [scripts/app_vulneravel.py](scripts/app_vulneravel.py)  
> Versao corrigida com consulta parametrizada: [scripts/app_seguro.py](scripts/app_seguro.py)

```python
import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()
    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
```

![Codigo vulneravel app.py aberto no VS Code](images/07-codigo-vulneravel-app-py.png)

---

### 5. Ligando o Hermes e Testando com o Prompt da Aula

Com a instalacao concluida, inicie o agente no terminal digitando:

```powershell
hermes
```

Depois que o Hermes iniciar dentro da pasta do projeto, use o **prompt da aula** abaixo para testar a analise de AppSec:

```text
Atue como um especialista em AppSec. Leia o arquivo app.py nesta pasta, identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura.
```

Depois de ler a explicacao e aplicar a correcao com **consultas parametrizadas** (usando placeholders `?` no SQLite, como em [scripts/app_seguro.py](scripts/app_seguro.py)), peca uma nova varredura ao agente para validar que o **SQL Injection** foi mitigado.

---

## Minha Parte (Evolucoes e Especializacao)

### Por que vale a pena usar um Agente de IA?

Num chat comum, a IA geralmente joga uma resposta generica sem conhecer o projeto e muitas vezes entrega comandos prontos sem nem perguntar como e o ambiente.

Com um **Agente de IA** configurado via `AGENTS.md`, `persona.md`, `knowledge/` e `skills/`, o jogo muda bastante:
- Ele assume uma postura de mentor em ciberseguranca defensiva;
- Consulta uma base de conhecimento propria antes de responder;
- Segue um roteiro definido (*skill*), fazendo perguntas de contexto antes de sugerir qualquer comando;
- Gera avaliacoes no mesmo padrao, o que ajuda muito na hora de comparar riscos e estudar.

---

### O que foi criado e alterado

1. **Base de Conhecimento de Seguranca ([`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md))**
   - Define **Vulnerabilidade**, **Ameaca** e **Risco** com exemplos praticos;
   - Explica a **Triade CID** (Confidencialidade, Integridade e Disponibilidade);
   - Padroniza os criterios de classificacao de risco (**Impacto**, **Probabilidade** e **Severidade**);
   - Reune boas praticas defensivas: consultas parametrizadas (*Prepared Statements*), principio do menor privilegio, defesa em profundidade e uso exclusivo em ambiente de laboratorio.

2. **Ajuste de Persona ([`agent/persona.md`](agent/persona.md))**
   - Adiciona a secao **Especializacao em Ciberseguranca (GuardiAI)**, reforcando postura investigativa (perguntar antes de agir), foco etico/defensivo e raciocinio estruturado.

3. **Novas Skills em `skills/`**
   - **Analise de Vulnerabilidades** ([`SKILL.md`](skills/vulnerability-analysis/SKILL.md) | [`README.md`](skills/vulnerability-analysis/README.md)):
     - Conduz a analise de codigo ou infraestrutura em 4 etapas: entender o cenario e coletar contexto (uma pergunta por vez), mapear a falha e o pilar da Triade CID afetado, emitir um **Relatorio de Analise de Risco padronizado** (Impacto, Probabilidade, Severidade e referencia MITRE ATT&CK / OWASP) e orientar a correcao segura.
   - **Trilha de Estudos em Ciberseguranca** ([`SKILL.md`](skills/security-study-path/SKILL.md) | [`README.md`](skills/security-study-path/README.md)):
     - Evolucao adicional que mapeia o nivel do estudante e monta uma trilha progressiva em 3 camadas: Base Obrigatoria (Redes, Linux e Fundamentos), Pratica Controlada e Especializacao (AppSec, Blue Team ou Red Team etico).

4. **Registro no Indice do Agente ([`AGENTS.md`](AGENTS.md))**
   - Inclusao de `agent/knowledge/security-basics.md` na secao de base de conhecimento;
   - Registro das duas novas *skills* na tabela oficial para que o Hermes saiba quando acionar cada uma.

5. **Organizacao de Scripts ([`scripts/`](scripts/))**
   - [`scripts/app_vulneravel.py`](scripts/app_vulneravel.py): codigo vulneravel (SQL Injection) usado nos testes iniciais;
   - [`scripts/app_seguro.py`](scripts/app_seguro.py): versao corrigida com consulta parametrizada.

---

### Skills do Agente (Resumo)

| Skill | Para que serve | Documentacao |
|-------|----------------|--------------|
| **Analise de Vulnerabilidades** | Investiga contexto, avalia Impacto/Probabilidade/Severidade no formato padrao e orienta correcoes seguras | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) |
| **Trilha de Ciberseguranca** | Monta uma trilha de estudos progressiva em seguranca (AppSec, Blue Team ou Red Team) | [`skills/security-study-path/SKILL.md`](skills/security-study-path/SKILL.md) |
| Plano de estudos | Organiza o que estudar, em que ordem e em quanto tempo | [`skills/study-plan/SKILL.md`](skills/study-plan/SKILL.md) |
| Destravar desafio | Conduz ate a solucao de um desafio sem dar a resposta pronta | [`skills/unblock-challenge/SKILL.md`](skills/unblock-challenge/SKILL.md) |
| Explicar conceito | Explica conceitos tecnicos com analogias e exemplos simples | [`skills/explain-concept/SKILL.md`](skills/explain-concept/SKILL.md) |
| Pesquisa na web | Responde duvidas atuais com fontes verificaveis | [`skills/web-search/SKILL.md`](skills/web-search/SKILL.md) |
| Revisao de portfolio | Da feedback sobre portfolio e GitHub | [`skills/portfolio-review/SKILL.md`](skills/portfolio-review/SKILL.md) |
| Caminho AI Builder | Ajuda a escolher o proximo passo na Carreira AI Builder | [`skills/ai-builder-path/SKILL.md`](skills/ai-builder-path/SKILL.md) |

---

### Como testar as novas skills no Hermes

Depois de rodar `hermes` na pasta raiz do projeto, voce pode testar os cenarios abaixo:

**1. Teste de Analise de Contexto (Infraestrutura de Laboratorio):**
```text
Tenho um servidor Ubuntu de laboratorio exposto na internet. O que devo fazer para deixa-lo seguro?
```
*(Com a skill `vulnerability-analysis`, o agente vai fazer perguntas de contexto antes de sair sugerindo comandos.)*

**2. Teste de Trilha de Ciberseguranca:**
```text
Quero comecar a estudar ciberseguranca e entender como funciona AppSec. Por onde devo comecar?
```

---

## Estrutura do Repositorio

```text
DIO-Desafio-3/
├── README.md                                Documentacao do projeto e passo a passo
├── AGENTS.md                                Definicao principal do agente (lida pelo harness)
├── CLAUDE.md                                Atalho para o Claude Code
├── agent/
│   ├── persona.md                           Personalidade e postura de ciberseguranca (GuardiAI)
│   └── knowledge/
│       ├── app.py                           Arquivo de teste criado durante a aula
│       ├── dio-platform.md                  Contexto sobre a plataforma DIO
│       ├── learning-experiences.md          Experiencias educacionais da DIO
│       └── security-basics.md               Fundamentos de seguranca e Triade CID
├── skills/
│   ├── vulnerability-analysis/              Skill de analise de vulnerabilidades + formato padrao
│   ├── security-study-path/                 Skill de trilha de estudos em ciberseguranca
│   └── ...                                  Demais skills nativas do DIO Agent
├── scripts/
│   ├── app_vulneravel.py                    Exemplo vulneravel (SQL Injection) para laboratorio
│   └── app_seguro.py                        Exemplo corrigido com consulta parametrizada
├── images/                                  Prints do passo a passo da aula e configuracao
└── docs/                                    Glossario e guias complementares
```
