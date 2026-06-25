# Perguntas para o Tech Lead

Data: 2026-06-25  
Contexto: coleta de dados para pesquisa sobre reestruturação arquitetural
(microsserviços → monolito modular / CORE Postalis)

> **Nota:** Perguntas originalmente planejadas sobre marcos, módulos e estrutura da equipe
> foram parcialmente respondidas via análise direta do ADO (ADRs, PRs, código-fonte).
> As seções abaixo indicam o que já foi confirmado e o que ainda precisa de validação.

---

## 1. Arquitetura Anterior — Deploy e Ambientes

**1.1** O fluxo `develop → stage → master` que observamos nos pipelines do GitLab
corresponde a `desenvolvimento → homologação → produção`? Existia algum ambiente
intermediário (ex.: QA, pré-prod) fora desse fluxo?

**1.2** O pipeline termina nos stages `build_image` (push da imagem Docker) e `3scale`
(registro no API gateway). O deploy efetivo nos ambientes era feito pelo OpenShift via
image stream trigger (automático ao receber nova imagem), ou havia um passo manual/
separado? Há algum log de deploy no OpenShift que registre histórico de publicações?

**1.3** Havia algum registro centralizado de deploys em produção (OpenShift event log,
planilha, e-mail de release)? Precisamos da frequência de publicação em produção por
serviço para o período P1 (até ~out/2025).

**1.4** O `web-support` era uma dependência direta de outros serviços (incluída como
biblioteca no build de cada API), ou atuava como serviço chamado em runtime? Mudanças
nele exigiam rebuild e redeploy de todos os serviços dependentes?

---

## 2. Escopo do Sistema Estudado (Sistema Alfa)

**2.1** Quais serviços do GitLab compõem o sistema estudado (Sistema Alfa)? Precisamos
delimitar quais `api-*` e projetos de frontend fazem parte do caso — e quais são
sistemas independentes fora do escopo.

**2.2** O `api-emprestimo-gin` tem ~50 branches de feature abertos e parou de fazer
merge para `master` em P23. Ele está em refatoração ativa? Faz parte do escopo do CORE
ou continua como sistema separado?

**2.3** *(Confirmada)* O aumento de PRs no `api-reinf` / `reinf-frontend` em P23 ocorreu
por conta do processo de homologação: o desenvolvimento foi encerrado e entregue para os
QAs, que geraram hotfixes e correções de bug direcionados à produção. Atividade de legado
em paralelo ao CORE — não faz parte da migração.

---

## 3. Marco da Reestruturação

> **Confirmado via ADO (não precisam ser respondidas — apenas validação):**
> - ADR-001 ("Monolito Modular com Spring Modulith") criado em **23/out/2025** por Fabrício F. Santos.
> - Primeiros commits no `poc-postalis-core`: **29–30/out/2025**.
> - Branch `develop` estabelecida como integração principal: **23/dez/2025** (PR #65).
> - Primeiro deploy em homologação (`hmo`): **10/mar/2026** (build #366).

**3.1** *(Parcialmente confirmada)* O ADO mostra ADR-001 criado em 23/out/2025 e a branch
`develop` estabelecida em 23/dez/2025. Isso confirma a "virada de ano" como período P2→P3?
Há alguma data ou evento organizacional que você definiria como o marco oficial
(ex.: apresentação para a diretoria, criação formal do time de arquitetura)?

**3.2** *(Confirmada — apenas validação)* O projeto ADO ficou ativo em set/2025, mas o ADR-001
é de 23/out/2025 e os primeiros commits de 29/out/2025. O intervalo set–out/2025 foi de
configuração do ambiente e formação do time antes do código? Isso está correto?

**3.3** A POC envolveu AWS + Azure DevOps simultaneamente, ou a AWS era apenas para
infraestrutura? Atualmente o CORE roda inteiramente no Azure? Ainda há componentes
ativos na AWS?

**3.4** O `core_postalis_etl_migracao_legado` está vazio (size=0). A migração de dados
do legado ainda não começou, ou está sendo feita por outro meio (script, processo manual)?

---

## 4. CORE Postalis — Nova Arquitetura

> **Confirmado via código-fonte e Backend.md (não precisam ser respondidas):**
> - 4 módulos de negócio confirmados no código: `cadastros`, `previdencia`, `emprestimo`, `identidade` + `shared`.
> - 32 ADRs documentados no `core_postalis_arquitetura_docs`.
> - Cada módulo tem schema isolado no PostgreSQL.

**4.1** *(Confirmada — apenas validação)* Identificamos 10 repositórios no projeto. O
`legado_postalis` (132 MB) é uma cópia do código GitLab para referência da equipe?
O `core_postalis_refinamento_tecnico` (292 MB) contém especificações funcionais?

**4.2** O ambiente de homologação está funcional desde 10/mar/2026 (primeiro build em `hmo`
detectado). Qual é a URL interna de acesso? Os 3 componentes (backend, frontend-online,
frontend-admin) estão todos acessíveis?

**4.3** *(Confirmada — apenas validação)* O Backend.md documenta os 4 módulos com Bounded
Contexts e Aggregates definidos. Esse documento reflete o estado atual implementado, ou
há módulos planejados ainda não iniciados (ex.: `notificacao` — ADR-019, `anexos` — ADR-020)?

**4.4** O ADR-024 indica que o Azure Service Bus foi removido (simplificação via Spring
Modulith Event Publication Registry). Isso está em produção/hmo? O Service Bus chegou
a ser usado em algum ambiente, ou foi revertido ainda na fase de desenvolvimento?

---

## 5. Custos de Nuvem

**5.1** Os custos dos ambientes (legado em produção e CORE em homologação) estão
tagueados por sistema/projeto na nuvem? É possível isolar o custo mensal do sistema
estudado dos demais?

**5.2** O legado roda em qual provedor/infraestrutura (on-premise OpenShift, Azure, outro)?
O CORE está no Azure (Azure DB for PostgreSQL, Blob Storage, App Insights confirmados).
São provedores distintos?

**5.3** Há dados de custo comparável entre os dois ambientes? Se não, como você descreveria
a diferença de custo percebida (maior, menor, similar)?

---

## 6. Runners e Infraestrutura de CI

**6.1** Os runners do GitLab são compartilhados entre todos os projetos ou cada equipe
tem runners dedicados? O tempo de build reflete custo direto de infraestrutura?

**6.2** O `api-calculo-folha` tem taxa de falha de 99,5% em P23 (quase todos os pipelines
falhando). Isso indica abandono do projeto, mudança de estratégia, ou um problema
técnico específico naquele serviço?

---

## 7. Survey — Universo Elegível

> **Confirmado via análise de PRs:**
> - Equipe de Arquitetura (fundadora): 5 pessoas (1 tech lead + 1 backend + 2 frontend + 1 DevOps).
> - Equipe de Desenvolvimento Geral: 9 pessoas no total (+ 2 backend + 1 fullstack + 1 frontend).
> - 6 membros identificados pelos e-mails nos PRs.

**7.1** *(Confirmada)* A listagem cruzada de PRs do ADO e membros dos grupos GitLab
(`postalisonline` + `postalisadmin`) confirma **sobreposição de 100%**: os 9 membros
ativos do CORE (Fabrício, João Vitor, Abel, Haryel, Tharlley, Eliana, Alder, Marcos,
Alessandro) aparecem nos dois sistemas, confirmando experiência com ambas as arquiteturas.
Apenas Maria Luiza (estagiária, recém-chegada) não tem histórico no GitLab.
O universo elegível do survey comparativo é portanto de **9 pessoas**.

**7.2** As equipes de `emprestimo` e `reinf` do GitLab são equipes distintas com perfis
técnicos diferentes, ou há sobreposição de membros com a equipe do CORE?

**7.3** O `web-support` do GitLab é mantido por uma única pessoa. Essa pessoa integra
a equipe atual do CORE?
