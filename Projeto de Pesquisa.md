# Projeto de Pesquisa

**Tema provisório:** Análise de vulnerabilidades em aplicações web geradas por IA a partir de prompts de usuários inexperientes

**Pergunta de pesquisa:** Como o uso de prompts por usuários inexperientes influencia a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders?

**Hipótese causal:** Prompts formulados por usuários inexperientes, especialmente quando vagos, incompletos ou sem requisitos explícitos de segurança, tendem a produzir aplicações web com maior incidência ou severidade de vulnerabilidades classificáveis por OWASP Top 10 e CWE.

**Status atual:** Fase 5 - início da coleta de dados.

---

## Controle do Projeto

Este arquivo é o documento principal do projeto. A cada nova aula adicionada em `aulas/`, uma nova fase deve ser anexada neste Markdown, mantendo histórico, decisões, entregáveis e pendências no mesmo lugar.

### Fontes Locais

| Tipo | Arquivo |
|---|---|
| Plano de ação | `Plano de Ação Reestruturação Projeto Pesquisa.md` |
| Projeto atual | `done/Projeto de Pesquisa Metodologia e Coleta.md` |
| Aula 02 | `aulas/Aula 02 - Do Tema ao Problema.pdf` |
| Aula 03 | `aulas/Aula 03 Pilar da Pesquisa (1).pdf` |
| Aula 04 | `aulas/Aula 04 Pesquisa em TI.pdf` |
| Aula 05 | `aulas/Aula 05 Mãos à Obra.pdf` |

### Regra de Atualização por Aula

1. Adicionar o PDF da aula em `aulas/`.
2. Criar uma nova fase neste arquivo, seguindo o padrão `## Fase N - Título`.
3. Registrar objetivo da fase, orientações da aula, aplicação no projeto, entregáveis e pendências.
4. Atualizar a seção `Status atual`.
5. Versionar a alteração no Git.

---

## Diagnóstico Inicial

O projeto possui boa base metodológica: há desenho experimental, pré-teste, proposta de coleta, uso de SAST, classificação por OWASP/CWE e análise quantitativa e qualitativa. A fragilidade principal está na fundamentação teórica inicial. A introdução e a revisão de literatura ainda não sustentam o nível metodológico do restante do trabalho.

O plano de ação definido a partir do feedback do professor estabelece que a prioridade é reconstruir a introdução e aprofundar a revisão de literatura antes de avançar plenamente na coleta de dados. A metodologia será preservada, mas precisa receber ajustes pontuais de precisão: classificação objetiva dos prompts, delimitação da amostra, padronização do controle experimental, formalização da auditoria manual e registro quantitativo do pré-teste.

---

## Fase 2 - Do Tema ao Problema

### Objetivo da Fase

Transformar o tema amplo em um problema de pesquisa delimitado, com contexto, lacuna, pergunta, hipótese e objetivos claramente formulados.

### Aplicação ao Projeto

O tema parte da relação entre IA generativa, AI app builders, usuários inexperientes e segurança de aplicações web. A delimitação proposta concentra a análise em aplicações web completas geradas por plataformas AI app builders a partir de prompts de usuários inexperientes.

O problema central é que aplicações geradas por IA podem funcionar corretamente do ponto de vista do usuário, mas ainda assim conter vulnerabilidades de segurança. Esse risco se torna mais relevante quando o usuário que formula o prompt não possui conhecimento técnico suficiente para solicitar autenticação adequada, validação de entradas, controle de acesso, proteção de dados, tratamento de erros ou configurações seguras.

### Problema de Pesquisa

Plataformas AI app builders reduzem barreiras técnicas para criação de software, mas podem gerar aplicações web com vulnerabilidades quando recebem prompts vagos, incompletos ou sem requisitos explícitos de segurança. Como usuários inexperientes tendem a avaliar o resultado pela funcionalidade aparente, falhas internas de segurança podem permanecer invisíveis até que sejam exploradas ou detectadas por auditoria.

### Pergunta de Pesquisa

Como o uso de prompts por usuários inexperientes influencia a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders?

### Hipótese

Prompts formulados por usuários inexperientes, especialmente quando vagos, incompletos ou sem requisitos explícitos de segurança, tendem a produzir aplicações web com maior incidência ou severidade de vulnerabilidades classificáveis por OWASP Top 10 e CWE.

### Objetivo Geral

Analisar de que forma prompts formulados por usuários inexperientes influenciam a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders.

### Objetivos Específicos

1. Mapear conceitos e estudos relacionados à geração de código por LLMs, AI app builders, vibe coding e segurança de aplicações web.
2. Gerar ou selecionar aplicações web criadas por plataformas AI app builders a partir de prompts simulando usuários inexperientes.
3. Classificar os prompts utilizados segundo critérios objetivos de complexidade e presença de requisitos técnicos ou de segurança.
4. Identificar vulnerabilidades no código gerado por meio de ferramentas SAST e checklist manual baseado no OWASP Top 10.
5. Classificar as vulnerabilidades encontradas segundo categorias OWASP Top 10, CWE e níveis de severidade.
6. Analisar a relação entre características dos prompts e a ocorrência de vulnerabilidades nas aplicações geradas.

### Entregáveis da Fase

- [x] Tema provisório delimitado.
- [x] Problema de pesquisa formulado.
- [x] Pergunta de pesquisa explicitada.
- [x] Hipótese causal definida.
- [x] Objetivo geral e objetivos específicos definidos.
- [ ] Validar a redação final da introdução com base nesta formulação.

---

## Fase 3 - Pilar da Pesquisa

### Objetivo da Fase

Construir a sustentação teórica do projeto, conectando conceitos fundamentais, referências acadêmicas e lacuna de pesquisa.

### Estrutura da Revisão de Literatura

#### 1. Geração de Código por IA e AI App Builders

A revisão deve explicar o uso de LLMs na geração de código e a evolução de ferramentas de apoio ao desenvolvimento para plataformas capazes de gerar aplicações completas a partir de linguagem natural. O texto precisa diferenciar assistentes de código, low-code, no-code e AI app builders, destacando capacidades, limitações e riscos da abstração técnica.

Referências locais relacionadas:

- `literaturas/Democratizing Software Engineering.pdf`
- `literaturas/Evolução da Programação e IA.pdf`
- `literaturas/Gerenciamento de Código com IA.pdf`
- `literaturas/Joona Heinonen 2025.pdf`

#### 2. Democratização do Desenvolvimento e Vibe Coding

Esta seção deve desenvolver o papel do usuário inexperiente. O usuário passa a atuar como formulador de intenção, descrevendo o que deseja em linguagem natural, sem necessariamente compreender arquitetura, dependências, autenticação, autorização, persistência de dados ou segurança.

Conceitos a desenvolver:

- Vibe coding.
- Usuário leigo ou desenvolvedor iniciante.
- Abstração técnica.
- Dependência excessiva da automação.
- Automation bias.
- Overreliance.
- Confusão entre aplicação funcional e aplicação segura.

Referências locais relacionadas:

- `literaturas/VIbecoding.pdf`
- `literaturas/AI-Assisted Development Junior Developer Roles.pdf`

#### 3. Segurança em Aplicações Web: OWASP Top 10 e CWE

A revisão precisa apresentar OWASP Top 10 e CWE como bases de classificação das vulnerabilidades. OWASP Top 10 deve ser tratado como referência de riscos críticos em aplicações web, enquanto CWE deve ser apresentado como taxonomia padronizada de fraquezas de software.

Categorias prioritárias para o estudo:

- A01: Broken Access Control.
- A03: Injection.
- A05: Security Misconfiguration.
- A06: Vulnerable and Outdated Components.
- A07: Identification and Authentication Failures.
- A08: Software and Data Integrity Failures.

#### 4. SAST e Auditoria Manual de Código

SAST deve ser fundamentado como técnica de análise estática capaz de detectar padrões de vulnerabilidade sem executar a aplicação. A revisão também deve reconhecer suas limitações, especialmente falsos positivos, falsos negativos, dependência da linguagem/framework e dificuldade para detectar falhas lógicas.

A auditoria manual baseada em checklist OWASP será usada para validar os achados automatizados e reduzir conclusões incorretas.

#### 5. Vulnerabilidades em Código Gerado por LLMs

Esta seção deve conectar geração de código por IA e segurança. A literatura deve sustentar que LLMs podem reproduzir padrões inseguros, omitir requisitos implícitos de segurança e gerar código aparentemente funcional com falhas classificáveis por CWE/OWASP.

Referências locais relacionadas:

- `literaturas/SafeGenBench Benchmark.pdf`
- `literaturas/AI Code Safety Evaluation.pdf`
- `literaturas/Estudo sobre Código Humano vs AI.pdf`

#### 6. Lacuna de Pesquisa

A literatura recente já apresenta contribuições sobre geração de código por LLMs, benchmarks de segurança, qualidade de código gerado por IA e impactos da automação no desenvolvimento de software. Entretanto, grande parte desses estudos se concentra em trechos isolados de código, tarefas específicas de programação ou avaliação de modelos em ambientes controlados.

Ainda são limitadas as pesquisas que investigam aplicações web completas produzidas por plataformas AI app builders, especialmente quando o processo de geração parte de prompts formulados por usuários inexperientes. Essa lacuna justifica a análise da relação entre intenção expressa em linguagem natural, código gerado e vulnerabilidades detectadas.

### Entregáveis da Fase

- [x] Estrutura de revisão de literatura definida.
- [x] Conceitos obrigatórios mapeados.
- [x] Referências locais associadas aos tópicos.
- [ ] Extrair citações e evidências dos PDFs de literatura.
- [ ] Redigir revisão de literatura completa com debate teórico.

---

## Fase 4 - Pesquisa em TI

### Objetivo da Fase

Consolidar o desenho metodológico da pesquisa, deixando explícitos tipo de pesquisa, abordagem, amostra, instrumentos, procedimentos, análise e controles experimentais.

### Caracterização Metodológica

A pesquisa caracteriza-se como estudo aplicado, explicativo e de métodos mistos. A dimensão quantitativa envolve contagem, classificação e comparação de vulnerabilidades detectadas. A dimensão qualitativa envolve análise dos prompts, identificação de lacunas de especificação, avaliação manual dos achados e interpretação da relação entre usuário inexperiente, automação e risco.

O desenho combina pesquisa experimental em ambiente controlado e análise empírica de aplicações web geradas por IA. A relação causal investigada segue o fluxo:

```text
Prompt do usuário inexperiente
        ↓
Interpretação pela plataforma AI app builder
        ↓
Geração da aplicação web
        ↓
Código-fonte e configuração da aplicação
        ↓
Detecção de vulnerabilidades por SAST
        ↓
Validação manual baseada em OWASP/CWE
        ↓
Análise da relação entre características do prompt e vulnerabilidades encontradas
```

### Delimitação da Amostra

A amostra experimental será composta inicialmente por 10 aplicações web geradas em ambiente controlado por uma mesma plataforma AI app builder, a partir de prompts previamente classificados em três níveis de complexidade. Repositórios públicos poderão ser usados como complemento, desde que possuam código-fonte disponível, documentação mínima e estrutura compatível com aplicações web.

### Critérios de Inclusão

- Aplicações web com código-fonte acessível.
- Aplicações geradas total ou majoritariamente por plataforma AI app builder ou fluxo de vibe coding.
- Projetos com estrutura mínima executável ou auditável.
- Presença de prompt, descrição do prompt ou evidência do processo de geração.

### Critérios de Exclusão

- Projetos sem código-fonte acessível.
- Projetos que não sejam aplicações web.
- Repositórios sem evidência mínima de geração por IA.
- Projetos impossíveis de analisar por ausência de arquivos essenciais.

### Controle Experimental

Para reduzir variáveis externas, a coleta experimental deve padronizar:

- Plataforma geradora principal.
- Tipo de aplicação solicitado.
- Escopo funcional mínimo.
- Ambiente de análise.
- Versão das ferramentas SAST.
- Checklist manual baseado no OWASP Top 10.
- Critério de severidade.

### Classificação de Complexidade dos Prompts

| Critério | Pontos |
|---|---:|
| Define tipo de aplicação | 1 |
| Define perfil de usuário | 1 |
| Define autenticação | 1 |
| Define banco de dados ou persistência | 1 |
| Define validação de entrada | 1 |
| Define permissões/acesso | 1 |
| Menciona segurança explicitamente | 1 |
| Menciona tratamento de erros/logs | 1 |

| Pontuação | Nível |
|---:|---|
| 0 a 2 | Baixa complexidade |
| 3 a 5 | Média complexidade |
| 6 a 8 | Alta complexidade |

Como critério complementar, será registrado o número de palavras do prompt:

| Nível | Critério complementar |
|---|---|
| Baixo | Até 50 palavras, sem requisitos técnicos ou de segurança |
| Médio | 51 a 120 palavras, com especificação funcional parcial |
| Alto | Mais de 120 palavras, com requisitos funcionais detalhados e menções técnicas ou de segurança |

### Entregáveis da Fase

- [x] Tipo e abordagem definidos.
- [x] Relação causal explicitada.
- [x] Critérios de complexidade do prompt definidos.
- [x] Critérios de inclusão e exclusão definidos.
- [x] Controles experimentais definidos.
- [ ] Confirmar plataforma geradora principal.
- [ ] Confirmar ferramenta SAST principal.

---

## Fase 5 - Mãos à Obra: Coleta de Dados

### Objetivo da Fase

Iniciar a coleta de dados com protocolo formal, registrando prompts, aplicações geradas, achados SAST, validação manual, classificação OWASP/CWE e relação entre características do prompt e vulnerabilidades encontradas.

### Decisões Pendentes Antes da Coleta Final

| Decisão | Status | Observação |
|---|---|---|
| Plataforma AI app builder principal | Pendente | Definir uma plataforma para reduzir variáveis externas |
| Stack gerada | Pendente | Padronizar se a ferramenta permitir |
| Ferramenta SAST principal | Pendente | Definir conforme stack |
| Quantidade final de aplicações | Proposto | 10 aplicações experimentais |
| Uso de repositórios públicos | Opcional | Usar apenas se houver evidência suficiente de geração por IA |
| Checklist manual | Definido | Baseado no OWASP Top 10 |

### Protocolo de Coleta

1. Definir plataforma geradora, stack e tipo de aplicação.
2. Criar conjunto de prompts classificados como baixa, média e alta complexidade.
3. Gerar aplicações em ambiente controlado.
4. Salvar prompt original, data, plataforma, configurações e código gerado.
5. Executar ferramenta SAST no código gerado.
6. Registrar achados brutos.
7. Validar achados manualmente com checklist OWASP.
8. Classificar vulnerabilidades confirmadas por OWASP, CWE e severidade.
9. Registrar falsos positivos e casos inconclusivos.
10. Analisar relação entre características dos prompts e vulnerabilidades.

### Dataset de Coleta

| Campo | Descrição |
|---|---|
| ID_Aplicacao | Identificador único da aplicação |
| Plataforma_Geradora | Ferramenta usada para gerar o projeto |
| Prompt_Original | Prompt utilizado |
| Qtde_Palavras_Prompt | Número de palavras do prompt |
| Pontuacao_Complexidade | Pontuação objetiva do prompt |
| Nivel_Complexidade | Baixo, médio ou alto |
| Ferramenta_SAST | Ferramenta utilizada |
| Total_Achados_SAST | Total bruto de achados |
| Total_Falsos_Positivos | Achados descartados após revisão manual |
| Total_Confirmados | Vulnerabilidades confirmadas |
| Categoria_OWASP | Categoria OWASP relacionada |
| Codigo_CWE | Código CWE relacionado |
| Severidade | Baixa, média, alta ou crítica |
| Evidencia | Trecho de código, arquivo ou configuração |
| Status_Validacao | Confirmada, falso positivo ou inconclusiva |

### Dados Qualitativos

| Campo | Descrição |
|---|---|
| Ausencia_Requisito_Seguranca | O prompt deixou de pedir autenticação, validação, permissões ou segurança? |
| Ambiguidade_Prompt | O prompt usou termos vagos ou genéricos? |
| Suposicao_Modelo | A IA assumiu comportamento não especificado? |
| Falha_Logica | Existe falha de regra de negócio ou acesso não detectável apenas por SAST? |
| Observacao_Auditor | Comentário manual do avaliador |

### Checklist Manual OWASP

| Categoria OWASP | Pergunta de auditoria | Evidência esperada |
|---|---|---|
| A01: Broken Access Control | Usuários conseguem acessar recursos sem permissão? | Rotas, endpoints ou telas sem verificação de acesso |
| A02: Cryptographic Failures | Dados sensíveis são armazenados ou transmitidos sem proteção? | Senhas, tokens, chaves ou dados pessoais expostos |
| A03: Injection | Entradas do usuário são tratadas sem validação/sanitização? | Queries, comandos ou filtros montados com dados externos |
| A04: Insecure Design | O fluxo da aplicação permite abuso lógico mesmo sem falha técnica direta? | Regras de negócio frágeis ou ausentes |
| A05: Security Misconfiguration | Existem configurações inseguras por padrão? | Debug ativo, CORS aberto, secrets no código |
| A06: Vulnerable and Outdated Components | Há dependências vulneráveis ou desatualizadas? | Relatório de dependências ou package lock |
| A07: Identification and Authentication Failures | Autenticação e sessão são implementadas de forma frágil? | Login sem proteção, sessão sem expiração, senha fraca |
| A08: Software and Data Integrity Failures | Há risco em atualizações, dependências ou dados não validados? | Dependências não verificadas, falta de integridade |
| A09: Security Logging and Monitoring Failures | A aplicação registra eventos relevantes de segurança? | Ausência de logs de autenticação, erro ou acesso |
| A10: SSRF | A aplicação realiza requisições externas controladas pelo usuário? | URLs externas sem validação |

### Tabela de Pré-Teste

| Aplicação | Complexidade do prompt | Achados SAST | Falsos positivos | Vulnerabilidades confirmadas | OWASP principal | CWE principal | Ajuste necessário |
|---|---:|---:|---:|---:|---|---|---|
| APP-01 | Baixa | A preencher | A preencher | A preencher | A preencher | A preencher | A preencher |
| APP-02 | Média | A preencher | A preencher | A preencher | A preencher | A preencher | A preencher |

### Entregáveis da Fase

- [x] Protocolo de coleta formalizado.
- [x] Campos quantitativos definidos.
- [x] Campos qualitativos definidos.
- [x] Checklist OWASP definido.
- [x] Tabela de pré-teste criada.
- [ ] Definir plataforma e stack.
- [ ] Criar prompts experimentais.
- [ ] Gerar APP-01 e APP-02 para pré-teste.
- [ ] Executar SAST no pré-teste.
- [ ] Validar achados manualmente.
- [ ] Preencher resultados quantitativos.

---

## Introdução Reestruturada - Rascunho Inicial

A inteligência artificial generativa tem ampliado sua presença no desenvolvimento de software ao permitir que modelos baseados em linguagem natural auxiliem na criação, modificação e explicação de código. Esse movimento intensifica uma tendência já observada em ferramentas low-code e no-code: a redução das barreiras técnicas para construção de sistemas digitais. Com o avanço dos AI app builders, a criação de aplicações deixa de depender exclusivamente da escrita manual de código e passa a ocorrer por meio de comandos textuais, nos quais o usuário descreve a funcionalidade desejada e a plataforma gera parte significativa da solução.

Essa transformação contribui para a democratização do desenvolvimento de software, pois permite que usuários com pouca experiência técnica criem protótipos, páginas, sistemas internos e aplicações web funcionais. Nesse cenário, o usuário passa a atuar como formulador de intenção: ele descreve o que deseja construir, mas nem sempre compreende as decisões técnicas tomadas pela ferramenta, como arquitetura, persistência de dados, autenticação, controle de acesso, validação de entradas, dependências e configurações de segurança.

O problema é que uma aplicação funcional não é necessariamente uma aplicação segura. Sistemas gerados por IA podem atender ao comportamento esperado na interface e, ainda assim, conter vulnerabilidades no código-fonte, nas dependências, nas regras de acesso ou nas configurações. Esse risco se torna mais crítico quando prompts formulados por usuários inexperientes omitem requisitos explícitos de segurança, como validação de entradas, proteção de dados sensíveis, controle de permissões, tratamento de erros e autenticação adequada.

Na segurança de aplicações web, referências como OWASP Top 10 e CWE oferecem bases importantes para classificar riscos, fraquezas e vulnerabilidades recorrentes. Ferramentas SAST também podem auxiliar na identificação de padrões inseguros no código, embora seus resultados dependam de validação manual devido à possibilidade de falsos positivos, falsos negativos e limitações na detecção de falhas lógicas.

Embora estudos recentes investiguem vulnerabilidades em códigos gerados por LLMs e discutam a democratização do desenvolvimento por meio de IA, ainda há escassez de pesquisas empíricas voltadas à análise de aplicações web completas geradas por plataformas AI app builders a partir de prompts formulados por usuários inexperientes. Essa lacuna dificulta compreender como a abstração da intenção em linguagem natural pode contribuir para a geração de falhas de segurança em sistemas funcionais, porém potencialmente vulneráveis.

Diante desse contexto, esta pesquisa busca responder à seguinte pergunta: como o uso de prompts por usuários inexperientes influencia a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders?

O objetivo geral é analisar de que forma prompts formulados por usuários inexperientes influenciam a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders. Para isso, a pesquisa pretende mapear conceitos relacionados à geração de código por IA, vibe coding e segurança de aplicações web; gerar ou selecionar aplicações web criadas por plataformas AI app builders; classificar os prompts utilizados segundo critérios objetivos; identificar vulnerabilidades por meio de SAST e auditoria manual; classificar os achados por OWASP, CWE e severidade; e analisar a relação entre características dos prompts e vulnerabilidades encontradas.

A justificativa acadêmica está na contribuição para a literatura sobre segurança em código gerado por IA, deslocando o foco de trechos isolados de código para aplicações web completas. A justificativa prática está no apoio a desenvolvedores, professores, equipes de segurança e usuários de ferramentas de IA na compreensão dos riscos de gerar software sem revisão técnica adequada. A justificativa social está no fato de que a democratização do desenvolvimento pode ampliar o acesso à criação de software, mas também pode popularizar aplicações inseguras, expondo usuários, dados pessoais e pequenos negócios a riscos de segurança.

---

## Próximas Ações

1. Extrair evidências e citações dos PDFs de literatura para transformar a revisão em texto acadêmico.
2. Definir plataforma AI app builder principal.
3. Definir ferramenta SAST compatível com a stack gerada.
4. Criar os prompts de pré-teste APP-01 e APP-02.
5. Executar o pré-teste e preencher a tabela quantitativa.
6. Revisar a introdução reestruturada após incorporar referências.
