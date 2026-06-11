# Plano de Ação para Reestruturação do Projeto de Pesquisa

**Tema provisório:** Análise de vulnerabilidades em aplicações web geradas por IA a partir de prompts de usuários inexperientes  
**Foco do ajuste:** Fortalecer a introdução e a revisão de literatura, mantendo a metodologia como base principal do trabalho.  
**Objetivo do plano:** Converter o feedback do professor em tarefas objetivas para corrigir o projeto, aumentar a consistência teórica e alinhar introdução, revisão, metodologia, coleta e pré-teste.

---

## 1. Diagnóstico Geral

O trabalho já apresenta uma base metodológica consistente, com desenho experimental, coleta de dados, uso de SAST, OWASP, CWE, análise quantitativa e análise qualitativa. O principal problema identificado está na fundamentação inicial do artigo: a introdução e a revisão de literatura ainda não sustentam teoricamente o nível metodológico do restante da pesquisa.

A prioridade, portanto, não é refazer o trabalho inteiro, mas reconstruir a parte teórica para que ela conduza logicamente à metodologia já planejada.

---

## 2. Objetivo Principal da Reestruturação

Reescrever a **introdução** e desenvolver uma **revisão de literatura robusta**, com progressão lógica, conceitos fundamentais e articulação entre os estudos existentes, de modo que o leitor compreenda:

1. O crescimento da IA generativa no desenvolvimento de software.
2. A evolução de low-code/no-code para plataformas AI app builders.
3. O fenômeno do vibe coding e a participação de usuários inexperientes.
4. Os riscos de segurança em aplicações web geradas por IA.
5. A relevância de OWASP Top 10, CWE e SAST para análise de vulnerabilidades.
6. A lacuna empírica que justifica a pesquisa.
7. A relação causal investigada: **prompt → código gerado → vulnerabilidade detectada**.

---

## 3. Pergunta de Pesquisa Recomendada

> Como o uso de prompts por usuários inexperientes influencia a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders?

Essa pergunta deve aparecer explicitamente na introdução. Ela precisa estar destacada antes dos objetivos.

---

## 4. Hipótese Causal Recomendada

> Prompts formulados por usuários inexperientes, especialmente quando vagos, incompletos ou sem requisitos explícitos de segurança, tendem a produzir aplicações web com maior incidência ou severidade de vulnerabilidades classificáveis por OWASP Top 10 e CWE.

Essa hipótese deve conectar diretamente o desenho experimental ao problema de pesquisa.

---

## 5. Plano de Ação por Prioridade

| Prioridade | Área | Problema identificado | Ação corretiva | Entregável |
|---|---|---|---|---|
| Alta | Introdução | Falta abertura formal e progressão lógica | Reescrever a introdução em blocos: contexto, problema, lacuna, pergunta, objetivos e justificativa | Nova introdução completa |
| Alta | Pergunta de pesquisa | Pergunta não explicitada | Inserir pergunta de pesquisa em parágrafo próprio | Pergunta destacada no texto |
| Alta | Revisão de literatura | Superficial e próxima de justificativa | Criar revisão em seções temáticas com debate teórico | Revisão com 5 a 6 subseções |
| Alta | Conceitos técnicos | OWASP, CWE e SAST não desenvolvidos | Explicar cada conceito e sua função na pesquisa | Subseções técnicas na revisão |
| Alta | Usuário inexperiente | Papel do usuário está pouco fundamentado | Desenvolver vibe coding, overreliance, automation bias e falta de conhecimento técnico | Subseção sobre fator humano |
| Média | Metodologia | Complexidade do prompt subjetiva | Definir critérios objetivos de classificação | Tabela de classificação dos prompts |
| Média | Amostra | Amostra pouco delimitada | Definir quantidade de aplicações e repositórios analisados | Critérios de inclusão/exclusão |
| Média | Controle experimental | Controle ainda pouco explícito | Padronizar plataforma, stack, tipo de aplicação e escopo funcional | Protocolo experimental |
| Média | Coleta | Relação causal pouco explícita | Declarar fluxo analítico: prompt → código → vulnerabilidade | Modelo causal no texto |
| Média | Pré-teste | Falta dado quantitativo | Incluir nº de achados, falsos positivos e vulnerabilidades confirmadas | Tabela do pré-teste |
| Média | Auditoria manual | Checklist pouco formal | Criar checklist baseado no OWASP Top 10 | Checklist de auditoria manual |

---

## 6. Estrutura Recomendada da Nova Introdução

A introdução deve ser reescrita do zero, em uma sequência lógica. Sugestão de estrutura:

### 6.1 Contextualização do Tema

Explicar o crescimento da IA generativa no desenvolvimento de software e como ferramentas baseadas em linguagem natural estão reduzindo barreiras técnicas para criação de sistemas.

**Pontos que precisam aparecer:**

- IA generativa aplicada ao desenvolvimento de software.
- Crescimento de ferramentas que geram código a partir de linguagem natural.
- Evolução de low-code/no-code para AI app builders.
- Aceleração da prototipação e da criação de aplicações web.

### 6.2 Democratização e AI App Builders

Mostrar que plataformas AI app builders permitem que usuários não especialistas criem aplicações funcionais sem necessariamente compreender o código gerado.

**Pontos que precisam aparecer:**

- Democratização do desenvolvimento.
- Usuário como formulador de intenção.
- Criação de software por prompts.
- Distanciamento entre funcionalidade percebida e qualidade interna do código.

### 6.3 Problema de Segurança

Explicar que aplicações geradas por IA podem conter falhas de segurança, ainda que funcionem corretamente na perspectiva do usuário final.

**Pontos que precisam aparecer:**

- Aplicações funcionais não são necessariamente seguras.
- Usuários inexperientes podem não identificar falhas de autenticação, validação, exposição de dados, injeção ou configurações inseguras.
- Vulnerabilidades podem ser classificadas por OWASP Top 10 e CWE.
- Ferramentas SAST podem detectar parte dessas falhas, mas exigem validação manual.

### 6.4 Lacuna de Pesquisa

Inserir a lacuna já existente, mas posicionada após a contextualização teórica.

**Formulação sugerida:**

> Embora estudos recentes já investiguem vulnerabilidades em códigos gerados por LLMs e discutam a democratização do desenvolvimento por meio de IA, ainda há escassez de pesquisas empíricas voltadas à análise de aplicações web completas geradas por plataformas AI app builders a partir de prompts formulados por usuários inexperientes. Essa lacuna dificulta compreender como a abstração da intenção em linguagem natural pode contribuir para a geração de falhas de segurança em sistemas funcionais, porém potencialmente vulneráveis.

### 6.5 Pergunta de Pesquisa

Inserir a pergunta em destaque:

> Como o uso de prompts por usuários inexperientes influencia a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders?

### 6.6 Objetivo Geral

> Analisar de que forma prompts formulados por usuários inexperientes influenciam a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders.

### 6.7 Objetivos Específicos

Sugestão de objetivos específicos:

1. Mapear conceitos e estudos relacionados à geração de código por LLMs, AI app builders, vibe coding e segurança de aplicações web.
2. Gerar ou selecionar aplicações web criadas por plataformas AI app builders a partir de prompts simulando usuários inexperientes.
3. Classificar os prompts utilizados segundo critérios objetivos de complexidade e presença de requisitos técnicos ou de segurança.
4. Identificar vulnerabilidades no código gerado por meio de ferramentas SAST e checklist manual baseado no OWASP Top 10.
5. Classificar as vulnerabilidades encontradas segundo categorias OWASP Top 10, CWE e níveis de severidade.
6. Analisar a relação entre características dos prompts e a ocorrência de vulnerabilidades nas aplicações geradas.

### 6.8 Justificativa

Dividir a justificativa em três dimensões:

#### Justificativa acadêmica

A pesquisa contribui para a literatura sobre segurança em código gerado por IA ao deslocar o foco de trechos isolados de código para aplicações web completas geradas por AI app builders.

#### Justificativa prática

O estudo pode auxiliar desenvolvedores, professores, equipes de segurança e usuários de ferramentas de IA a compreenderem riscos de geração automatizada de aplicações sem revisão técnica adequada.

#### Justificativa social

A democratização do desenvolvimento pode ampliar o acesso à criação de software, mas também pode popularizar aplicações inseguras, expondo usuários, dados pessoais e pequenos negócios a riscos de segurança.

---

## 7. Estrutura Recomendada da Revisão de Literatura

A revisão deve deixar de ser apenas justificativa e passar a funcionar como debate teórico. Sugestão de organização:

---

### 7.1 Geração de Código por IA e AI App Builders

**Objetivo da seção:** explicar o fenômeno técnico e contextual.

**Conteúdo obrigatório:**

- LLMs aplicados à geração de código.
- Diferença entre assistentes de código, no-code, low-code e AI app builders.
- Geração de aplicações completas a partir de linguagem natural.
- Capacidades e limitações da geração automatizada.
- Relação com produtividade, prototipação e abstração técnica.

**Artigos que podem sustentar:**

- Wang et al. (2024)
- Gadde (2025)
- Adam (2026)
- Ferino et al. (2025)
- Heinonen (2025)

**Resultado esperado da seção:** o leitor deve entender por que aplicações geradas por IA são um objeto de pesquisa relevante.

---

### 7.2 Democratização do Desenvolvimento e Vibe Coding

**Objetivo da seção:** desenvolver o papel do usuário inexperiente.

**Conteúdo obrigatório:**

- Vibe coding como desenvolvimento orientado por intenção.
- Usuário inexperiente como agente que descreve o que quer, mas não necessariamente entende como o sistema funciona.
- Risco de confundir funcionamento aparente com qualidade técnica.
- Dependência excessiva da automação.
- Falta de revisão técnica e ausência de conhecimento de segurança.

**Conceitos importantes:**

- Overreliance.
- Automation bias.
- Abstração técnica.
- Falta de literacia em segurança de software.
- Usuário leigo ou desenvolvedor iniciante.

**Resultado esperado da seção:** demonstrar que o fator humano é central para a pesquisa, não apenas a ferramenta de IA.

---

### 7.3 Segurança em Aplicações Web: OWASP Top 10 e CWE

**Objetivo da seção:** fundamentar o critério de classificação das vulnerabilidades.

**Conteúdo obrigatório:**

- Segurança de aplicações web.
- OWASP Top 10 como referência de riscos críticos em aplicações web.
- CWE como taxonomia padronizada de fraquezas de software.
- Diferença entre vulnerabilidade, fraqueza, risco e severidade.
- Exemplos relevantes:
  - Injection.
  - Broken Access Control.
  - Identification and Authentication Failures.
  - Security Misconfiguration.
  - Vulnerable and Outdated Components.
  - Software and Data Integrity Failures.

**Resultado esperado da seção:** justificar por que OWASP e CWE serão usados na análise.

---

### 7.4 SAST e Auditoria Manual de Código

**Objetivo da seção:** fundamentar os instrumentos de coleta e análise.

**Conteúdo obrigatório:**

- SAST como análise estática de código.
- Vantagem: identifica padrões de vulnerabilidade sem executar a aplicação.
- Limitações:
  - Falsos positivos.
  - Falsos negativos.
  - Dependência da linguagem/framework.
  - Dificuldade em detectar falhas lógicas e de regra de negócio.
- Necessidade de validação manual.
- Uso de checklist baseado em OWASP.

**Resultado esperado da seção:** justificar o uso combinado de ferramenta automatizada e auditoria manual.

---

### 7.5 Vulnerabilidades em Código Gerado por LLMs

**Objetivo da seção:** conectar geração de código por IA com segurança.

**Conteúdo obrigatório:**

- Evidências de que LLMs podem gerar código vulnerável.
- Modelos treinados com bases públicas podem reproduzir padrões inseguros.
- Benchmarks de segurança em código gerado por IA.
- Comparação entre código humano e código gerado por IA.
- Limitações dos modelos ao lidar com requisitos implícitos de segurança.

**Artigos que podem sustentar:**

- Wang et al. (2024)
- Cotroneo, Improta e Liguori (2025)
- Li et al. (2025)
- Vadisetty et al. (2023)

**Resultado esperado da seção:** mostrar que a hipótese da pesquisa tem suporte na literatura.

---

### 7.6 Lacuna de Pesquisa

**Objetivo da seção:** fechar a revisão e justificar o estudo.

**Texto-base sugerido:**

> A literatura recente já apresenta contribuições relevantes sobre geração de código por LLMs, benchmarks de segurança, qualidade de código gerado por IA e impactos da automação no desenvolvimento de software. Entretanto, observa-se que grande parte desses estudos se concentra em trechos isolados de código, tarefas específicas de programação ou avaliação de modelos em ambientes controlados. Ainda são limitadas as pesquisas que investigam aplicações web completas produzidas por plataformas AI app builders, especialmente quando o processo de geração parte de prompts formulados por usuários inexperientes. Assim, permanece aberta a necessidade de compreender como a abstração da intenção em linguagem natural pode influenciar a superfície de ataque de aplicações funcionais, mas potencialmente inseguras.

---

## 8. Ajustes Pontuais na Metodologia

A metodologia atual deve ser mantida, mas precisa de maior precisão em alguns pontos.

### 8.1 Definir a Complexidade do Prompt

Evitar classificar o prompt apenas como “baixo”, “médio” ou “alto” sem critério. Usar critérios objetivos.

| Nível | Critério sugerido |
|---|---|
| Baixo | Até 50 palavras, sem requisitos técnicos, sem menção a segurança, autenticação ou validação |
| Médio | 51 a 120 palavras, com alguma especificação funcional, mas pouca ou nenhuma instrução de segurança |
| Alto | Mais de 120 palavras, com requisitos funcionais detalhados e menção explícita a autenticação, permissões, validação, banco de dados ou segurança |

Também pode ser criada uma pontuação:

| Critério | Pontos |
|---|---|
| Define tipo de aplicação | +1 |
| Define perfil de usuário | +1 |
| Define autenticação | +1 |
| Define banco de dados ou persistência | +1 |
| Define validação de entrada | +1 |
| Define permissões/acesso | +1 |
| Menciona segurança explicitamente | +1 |
| Menciona tratamento de erros/logs | +1 |

Classificação:

- 0 a 2 pontos: baixa complexidade.
- 3 a 5 pontos: média complexidade.
- 6 a 8 pontos: alta complexidade.

---

### 8.2 Delimitar a Amostra

Definir de forma explícita:

- Quantas aplicações serão geradas experimentalmente.
- Quantos repositórios públicos serão analisados, se houver.
- Quais plataformas serão usadas.
- Quais tipos de aplicação serão gerados.
- Quais critérios de inclusão e exclusão serão aplicados.

**Sugestão de delimitação:**

> A amostra experimental será composta por 10 aplicações web geradas em ambiente controlado por uma mesma plataforma AI app builder, a partir de prompts previamente classificados em três níveis de complexidade. Adicionalmente, poderão ser analisados até 10 repositórios públicos identificados como projetos gerados por ferramentas de IA ou vibe coding, desde que possuam código-fonte disponível, documentação mínima e estrutura compatível com aplicações web.

---

### 8.3 Padronizar o Controle Experimental

Para reduzir variáveis externas, definir:

- Uma única plataforma principal.
- Um mesmo tipo de aplicação.
- Mesma stack, se a plataforma permitir.
- Mesmo navegador/ambiente.
- Mesma versão das ferramentas SAST.
- Mesmo checklist manual.
- Mesmo critério de severidade.

**Exemplo de padronização:**

> Todos os prompts experimentais serão utilizados em uma mesma plataforma AI app builder, solicitando a criação de aplicações web com funcionalidades equivalentes, como cadastro, autenticação, listagem, edição e exclusão de dados. As aplicações geradas serão analisadas no mesmo ambiente de sandbox e submetidas às mesmas ferramentas SAST e ao mesmo checklist manual baseado no OWASP Top 10.

---

### 8.4 Explicitar a Relação Causal

Inserir no método o seguinte fluxo:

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

---

## 9. Ajustes na Coleta de Dados

### 9.1 Dados Quantitativos Obrigatórios

Cada aplicação deve gerar os seguintes dados:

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

---

### 9.2 Dados Qualitativos Obrigatórios

Além da contagem de vulnerabilidades, registrar:

| Campo | Descrição |
|---|---|
| Ausencia_Requisito_Seguranca | O prompt deixou de pedir autenticação, validação, permissões ou segurança? |
| Ambiguidade_Prompt | O prompt usou termos vagos ou genéricos? |
| Suposicao_Modelo | A IA assumiu comportamento não especificado? |
| Falha_Logica | Existe falha de regra de negócio ou acesso não detectável apenas por SAST? |
| Observacao_Auditor | Comentário manual do avaliador |

---

## 10. Formalização do Pré-Teste

O pré-teste precisa deixar claro o que foi testado, o que foi medido e o que foi ajustado.

### 10.1 Estrutura Recomendada do Relatório de Pré-Teste

1. Objetivo do pré-teste.
2. Quantidade de aplicações avaliadas.
3. Plataforma utilizada.
4. Prompts utilizados.
5. Ferramenta SAST utilizada.
6. Checklist manual aplicado.
7. Quantidade de achados brutos.
8. Quantidade de falsos positivos.
9. Quantidade de vulnerabilidades confirmadas.
10. Principais categorias OWASP/CWE encontradas.
11. Problemas encontrados no protocolo.
12. Ajustes realizados antes da coleta final.
13. Justificativa do tamanho reduzido, caso o pré-teste permaneça com poucas aplicações.

### 10.2 Tabela Recomendada para o Pré-Teste

| Aplicação | Complexidade do prompt | Achados SAST | Falsos positivos | Vulnerabilidades confirmadas | OWASP principal | CWE principal | Ajuste necessário |
|---|---:|---:|---:|---:|---|---|---|
| APP-01 | Baixa | A preencher | A preencher | A preencher | A preencher | A preencher | A preencher |
| APP-02 | Média | A preencher | A preencher | A preencher | A preencher | A preencher | A preencher |

---

## 11. Checklist Manual Baseado no OWASP Top 10

Este checklist pode ser usado para formalizar a auditoria manual.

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

---

## 12. Roteiro de Execução

### Semana 1 — Reestruturação da Introdução

**Tarefas:**

- [ ] Reescrever abertura formal do tema.
- [ ] Inserir contexto sobre IA generativa, no-code, low-code e AI app builders.
- [ ] Explicar riscos de segurança em aplicações web geradas por IA.
- [ ] Inserir lacuna de pesquisa.
- [ ] Inserir pergunta de pesquisa.
- [ ] Inserir objetivo geral e objetivos específicos.
- [ ] Inserir hipótese causal.
- [ ] Inserir justificativa acadêmica, prática e social.

**Entregável:** Introdução reescrita com 6 a 10 parágrafos.

---

### Semana 2 — Desenvolvimento da Revisão de Literatura

**Tarefas:**

- [ ] Criar seção sobre geração de código por IA.
- [ ] Criar seção sobre AI app builders e vibe coding.
- [ ] Criar seção sobre OWASP Top 10 e CWE.
- [ ] Criar seção sobre SAST e suas limitações.
- [ ] Criar seção sobre vulnerabilidades em código gerado por LLMs.
- [ ] Criar seção sobre usuários inexperientes, automation bias e overreliance.
- [ ] Finalizar com lacuna de pesquisa consolidada.

**Entregável:** Revisão de literatura com 5 a 6 subseções.

---

### Semana 3 — Ajustes Metodológicos

**Tarefas:**

- [ ] Definir critérios objetivos para complexidade do prompt.
- [ ] Delimitar amostra experimental.
- [ ] Definir critérios de inclusão e exclusão de repositórios, se utilizados.
- [ ] Padronizar plataforma, stack e tipo de aplicação.
- [ ] Inserir modelo causal prompt → vulnerabilidade.
- [ ] Revisar instrumentos de coleta.

**Entregável:** Metodologia revisada e mais objetiva.

---

### Semana 4 — Pré-Teste e Coleta

**Tarefas:**

- [ ] Executar ou revisar o pré-teste.
- [ ] Preencher tabela de resultados quantitativos.
- [ ] Calcular falsos positivos.
- [ ] Validar manualmente achados SAST.
- [ ] Aplicar checklist OWASP.
- [ ] Registrar ajustes do protocolo.
- [ ] Justificar tamanho do pré-teste, se reduzido.

**Entregável:** Relatório de pré-teste formalizado.

---

## 13. Critérios de Aceite Antes de Enviar ao Professor

Antes de reenviar o trabalho, verificar se cada item abaixo foi atendido.

### Introdução

- [ ] A introdução tem abertura formal do tema.
- [ ] O texto apresenta progressão lógica.
- [ ] O crescimento dos AI app builders é contextualizado.
- [ ] A democratização do desenvolvimento é explicada.
- [ ] Os riscos de segurança são apresentados.
- [ ] A lacuna aparece de forma clara.
- [ ] A pergunta de pesquisa está explicitada.
- [ ] Objetivo geral e objetivos específicos estão alinhados à pergunta.
- [ ] A hipótese causal está declarada.
- [ ] A justificativa contempla academia, indústria e sociedade.

### Revisão de Literatura

- [ ] A revisão possui mais de um parágrafo.
- [ ] Há debate teórico, não apenas justificativa.
- [ ] OWASP Top 10 é explicado.
- [ ] CWE é explicado.
- [ ] SAST é explicado com limitações.
- [ ] LLMs e geração de código são desenvolvidos.
- [ ] Vibe coding é desenvolvido.
- [ ] O papel de usuários inexperientes é discutido.
- [ ] Os artigos são comparados e conectados entre si.
- [ ] A lacuna aparece como conclusão da revisão.

### Metodologia

- [ ] A complexidade do prompt tem critério objetivo.
- [ ] A amostra está delimitada.
- [ ] Há critérios de inclusão e exclusão.
- [ ] O controle experimental está explícito.
- [ ] A plataforma/stack está padronizada.
- [ ] A relação causal prompt → vulnerabilidade aparece no método.

### Coleta e Pré-Teste

- [ ] Há número de vulnerabilidades encontradas.
- [ ] Há percentual ou quantidade de falsos positivos.
- [ ] Há vulnerabilidades confirmadas manualmente.
- [ ] O checklist OWASP foi incluído.
- [ ] O tamanho reduzido do pré-teste foi justificado ou ampliado.
- [ ] A estrutura de dataset está clara.

---

## 14. Ordem Recomendada de Trabalho

Não começar pela metodologia. A ordem mais eficiente é:

1. Reescrever a introdução.
2. Desenvolver a revisão de literatura.
3. Consolidar a lacuna.
4. Ajustar pergunta, objetivo e hipótese.
5. Revisar metodologia apenas nos pontos criticados.
6. Formalizar pré-teste.
7. Revisar coerência entre todas as seções.
8. Ajustar ABNT e referências.

---

## 15. Resultado Esperado

Ao final da aplicação deste plano, o trabalho deverá apresentar:

- Introdução com progressão científica clara.
- Pergunta de pesquisa explicitada.
- Revisão de literatura estruturada, profunda e conectada aos artigos.
- Fundamentação adequada de OWASP, CWE, SAST, LLMs, AI app builders e usuários inexperientes.
- Metodologia alinhada ao problema.
- Coleta com dados quantitativos e qualitativos.
- Pré-teste mais formal e defensável.
- Potencial de melhoria para submissão acadêmica ou publicação científica.

---

## 16. Próximo Entregável Recomendado

O próximo arquivo a ser produzido deve ser:

**Versão revisada da Introdução + Revisão de Literatura**

Essa versão deve ser priorizada porque é exatamente a parte apontada pelo professor como mais frágil. A metodologia deve ser apenas ajustada depois que a base teórica estiver consistente.
