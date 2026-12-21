🚀 DIO Agent — Mentor de Cibersegurança (Análise de Vulnerabilidades)

📌 Sobre o projeto

Este projeto consiste na especialização do **DIO Agent** (repositório base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)) para atuar como um **mentor de cibersegurança** focado em análise de vulnerabilidades. Executado no **Hermes** pelo terminal integrado do VS Code, o agente foi adaptado exclusivamente por meio de arquivos em Markdown — sem treinamento de modelos — para conduzir análises de segurança de forma profissional.

Em vez de entregar respostas prontas ou comandos genéricos, o agente especializado entende o contexto do ambiente, avalia impacto, probabilidade e severidade, e orienta a correção passo a passo com foco defensivo. Durante o desenvolvimento, foram aplicados conceitos fundamentais de AppSec, análise de risco, tríade CIA (Confidencialidade, Integridade e Disponibilidade), MITRE ATT&CK e boas práticas de engenharia de prompts baseada em arquivos.

🎯 Objetivos

- Transformar o DIO Agent em um mentor de cibersegurança capaz de conduzir análises de vulnerabilidades de forma estruturada.
- Implementar uma nova skill (`vulnerability-analysis`), base de conhecimento (`security-basics.md`), ajustes de persona (`persona.md`) e registro na tabela de skills (`AGENTS.md`).
- Aplicar conceitos de Segurança da Informação (vulnerabilidade, ameaça, risco, tríade CIA) e AppSec (identificação e mitigação de SQL Injection).
- Garantir que o agente faça perguntas de contexto antes de sugerir comandos, entregando análises padronizadas com impacto, probabilidade e severidade.
- Desenvolver competências práticas em cibersegurança defensiva, uso de agentes de IA em terminal (Hermes) e documentação técnica para portfólio.

🖥️ 1. Arquitetura e configuração do ambiente

Ambiente utilizado

- Sistema Operacional: macOS
- Editor: Visual Studio Code (terminal integrado `zsh`)
- Harness de execução: Hermes
- Python: 3.14.3
- Repositório Base: `https://github.com/digitalinnovationone/dio-agent`
- Ambiente de testes: Código e servidores exclusivamente de laboratório próprio.

Tecnologias e configurações

- **Hermes**: Harness utilizado para executar o agente localmente via terminal.
- **Markdown**: Linguagem utilizada para estruturar a skill, o conhecimento, a persona e as regras do agente.
- **Python (`agent/app.py`)**: Aplicação de laboratório criada para simular e corrigir vulnerabilidade de SQL Injection com SQLite.
- **Git / GitHub**: Controle de versão e publicação do repositório.

Preparação do ambiente

1. Instalação do Hermes seguindo a documentação oficial indicada no repositório base.
2. Clone do repositório base do DIO Agent e acesso à pasta do projeto.

Exemplo de comando:

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
cd dio-agent-main
hermes
```

> ⚠️ **Atenção:** O comando `hermes` deve ser executado com o terminal aberto **dentro da pasta do projeto**. Caso contrário, o agente não localizará os arquivos de configuração, skills e conhecimento.

Validação do ambiente

A validação foi realizada iniciando o Hermes no terminal integrado do VS Code e confirmando o carregamento dos arquivos base (`AGENTS.md`, `agent/persona.md` e `skills/`).

⚙️ 2. Desenvolvimento e procedimentos realizados

Etapa 1 — Identificação e correção de SQL Injection (`agent/app.py`)

Objetivo: Avaliar o comportamento do agente diante de uma vulnerabilidade clássica de AppSec (SQL Injection) e validar a identificação, explicação e correção do problema.

Procedimento:

1. Criação do arquivo `agent/app.py` com a função `fazer_login(usuario, senha)` utilizando SQLite.
2. Solicitação ao agente no Hermes para identificar a vulnerabilidade, citar a técnica correspondente no **MITRE ATT&CK** (`T1190 - Exploit Public-Facing Application`) e reescrever o código com consulta parametrizada.

Comandos ou configurações utilizados:

```python
query = "SELECT 1 FROM usuario WHERE username = ? AND password = ? LIMIT 1"
with sqlite3.connect("banco_de_dados.db") as conexao:
    resultado = conexao.execute(query, (usuario, senha)).fetchone()
```

Desafio técnico encontrado:

Garantir que a explicação não se limitasse apenas à correção sintática, mas também abordasse o impacto e a técnica de exploração.

Solução aplicada:

Direcionamento explícito do agente para análise AppSec e posterior padronização desse comportamento na nova skill.

Resultado obtido:

O agente identificou a injeção SQL crítica, citou o MITRE ATT&CK `T1190`, aplicou parâmetros vinculados no SQLite e validou a compilação com `python -m py_compile app.py`.

Evidência:

[![Identificação e correção de SQL Injection no app.py com MITRE ATT&CK T1190](imagens/01-corrigindo_erros)](imagens/01-corrigindo_erros)

Etapa 2 — Validação da mitigação com testes locais

Objetivo: Confirmar que a consulta parametrizada mitigou efetivamente o SQL Injection sem quebrar o funcionamento legítimo do login.

Procedimento:

1. Execução de nova varredura pelo Hermes no `agent/app.py`.
2. Teste automatizado em diretório temporário validando: credenciais válidas (`Acesso Permitido!`), senha incorreta (`Acesso Negado.`) e entrada SQL manipulada (`' OR 1=1 --`, retornando `Acesso Negado.`).

Desafio técnico encontrado:

Confirmar que entradas maliciosas com sintaxe SQL não contornavam mais a autenticação.

Solução aplicada:

Execução de script de teste isolado pelo próprio agente para comprovar a rejeição de payloads de SQL Injection.

Resultado obtido:

Mitigação confirmada com sucesso para a função `fazer_login`.

Evidência:

[![Validação da mitigação de SQL Injection com testes automatizados no Hermes](imagens/02-erros_corrigidos)](imagens/02-erros_corrigidos)

Etapa 3 — Criação da skill `vulnerability-analysis` e especialização do agente

Objetivo: Ensinar ao agente um roteiro defensivo de análise de vulnerabilidades por meio de arquivos Markdown, sem treinamento de modelo.

Procedimento:

1. Criação da pasta `skills/vulnerability-analysis/` contendo `SKILL.md` (com as seções `Resumo`, `Conceito`, `Impacto`, `Investigacao` e `Regras` com diretrizes de *Nunca* e *Sempre*) e `README.md`.
2. Criação de `agent/knowledge/security-basics.md`, ajustes em `agent/persona.md` e registro da skill na tabela do `AGENTS.md`.

Desafio técnico encontrado:

Garantir que a skill deixasse explícitas as regras defensivas para nunca incentivar ataques contra sistemas reais ou fornecer instruções de invasão.

Solução aplicada:

Estruturação clara das seções e regras no `SKILL.md` com foco em segurança defensiva, raciocínio e ambientes de laboratório.

Resultado obtido:

Agente especializado e integrado ao fluxo do Hermes, aplicando o roteiro defensivo da skill `vulnerability-analysis`.

Evidência:

[![Estrutura da skill vulnerability-analysis e regras defensivas no SKILL.md](imagens/03-criando-skills)](imagens/03-criando-skills)

📊 3. Resultados e validação

- Especialização completa do DIO Agent como mentor de cibersegurança utilizando apenas arquivos Markdown.
- Identificação, explicação (com MITRE ATT&CK `T1190`) e mitigação de SQL Injection validadas no `agent/app.py`.
- Testes locais automatizados comprovando que entradas manipuladas (`' OR 1=1 --`) são rejeitadas.

Validação:

Os resultados foram validados diretamente no terminal do VS Code com o Hermes rodando na pasta do projeto, por meio da compilação (`py_compile`), testes funcionais em SQLite e revisão da estrutura do `SKILL.md`.

🛡️ 4. Segurança, boas práticas e considerações técnicas

- Todos os testes foram realizados exclusivamente em código próprio e ambiente de laboratório.
- A skill foi escrita com regras estritamente defensivas (*Nunca incentivar ataques contra sistemas reais ou fornecer instruções para invasão*).
- Limitação técnica: a qualidade da análise depende da clareza das instruções em Markdown e do contexto fornecido pelo usuário.
- Recomendação: em produção, além de consultas parametrizadas, armazenar senhas com hash próprio (como `Argon2id`) em vez de texto puro.

📸 5. Evidências do projeto

As capturas de tela estão organizadas na pasta `imagens/`.

| Evidência | Descrição |
| :--- | :--- |
| `01-corrigindo-erros.png` | Identificação e correção de SQL Injection no `agent/app.py` com citação ao MITRE ATT&CK `T1190`. |
| `02-erros_corrigidos.png` | Validação da mitigação com testes locais confirmando rejeição de `' OR 1=1 --`. |
| `03-criando-skills.png` | Estrutura do `SKILL.md` em `skills/vulnerability-analysis/` com regras defensivas. |

Registro visual

Análise e correção de SQL Injection (`agent/app.py`)

[![Identificação e correção de SQL Injection no app.py com MITRE ATT&CK T1190](imagens/01-corrigindo-erros)](imagens/01-corrigindo-erros)

Validação da mitigação com testes locais

[![Validação da mitigação de SQL Injection com testes automatizados no Hermes](imagens/02-erros-corrigidos)](imagens/02-erros-corrigidos)

Skill `vulnerability-analysis` (`SKILL.md`)

[![Estrutura da skill vulnerability-analysis e regras defensivas no SKILL.md](imagens/03-criando-skills)](imagens/03-criando-skills)

📚 6. Principais aprendizados

Durante o desenvolvimento deste projeto, foram trabalhados conhecimentos importantes:

- Como especializar agentes de IA apenas com arquivos estruturados (skills, base de conhecimento e persona), sem necessidade de treinar modelos.
- Aplicação prática de conceitos de cibersegurança: vulnerabilidade, ameaça, risco, tríade CIA, AppSec (SQL Injection e parametrização) e MITRE ATT&CK (`T1190`).
- Importância da coleta de contexto e avaliação de impacto, probabilidade e severidade antes de propor soluções técnicas.
- Organização de documentação técnica e evidências para portfólio profissional.

⚙️ 7. Tecnologias e ferramentas utilizadas

| Tecnologia / Ferramenta | Aplicação |
| :--- | :--- |
| Hermes | Execução do DIO Agent localmente via terminal do VS Code. |
| Markdown | Criação da skill, base de conhecimento, persona e regras em `AGENTS.md`. |
| Python / SQLite | Criação e teste do `agent/app.py` para simulação e mitigação de SQL Injection. |
| Git / GitHub | Versionamento e publicação do projeto em repositório público. |

⚠️ 8. Considerações finais

Este projeto demonstrou na prática como é possível transformar um agente de IA genérico em um mentor especializado em cibersegurança por meio de engenharia de contexto e arquivos bem estruturados. A experiência reforçou a importância do pensamento crítico, da análise de risco e da postura defensiva na resolução de problemas reais.

> **Aviso:** Todo o conteúdo, código e cenários presentes neste repositório têm finalidade exclusivamente educacional e foram testados em ambientes de laboratório controlados.

🎓 9. Origem do projeto

Plataforma: DIO (Digital Innovation One)

Bootcamp / Formação: [Nome da formação / bootcamp]

Módulo / Desafio: Criando um Mentor de Cibersegurança com o DIO Agent

Referências:

- [Repositório Base — DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- Documentação oficial do Hermes
- MITRE ATT&CK Framework

Desenvolvido para fins educacionais e como parte da construção do meu portfólio profissional em tecnologia.

Autor: Weslley Almeida

[GitHub](https://github.com/SEU-USUARIO)
