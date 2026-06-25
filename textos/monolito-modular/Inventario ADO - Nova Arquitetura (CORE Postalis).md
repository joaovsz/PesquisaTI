# Inventário ADO — Nova Arquitetura (CORE Postalis)

**Gerado em:** 2026-06-25  
**Fonte:** Azure DevOps — Organização: Postalis | Projeto: CORE Postalis  
**Project ID:** `dbd9241d-5cd3-4764-a0b8-67f47392b925`  
**Período de referência (P3):** A partir de 23/dez/2025 (branch `develop` estabelecida — confirmado por PRs)

---

## 1. Marco da Reestruturação

| Evento | Data | Fonte |
|---|---|---|
| **ADR-001 criado** ("Monolito Modular com Spring Modulith") | **2025-10-23** | ADR-001 (autor: Fabrício F. Santos) |
| Primeiros work items criados (WI #575 "Criação codebase backend") | 2025-10-27 | ADO WIQL |
| Primeiros PRs (POC, branch `poc-postalis-core`) | 2025-10-29 | PR #9, #11 |
| Primeiros commits no `poc-postalis-core` | 2025-10-29–30 | ADO Commits |
| Bulk de tasks de infraestrutura e módulos | 2025-11-02–03 | ADO WIs #759–1016 |
| POC concluída — últimos PRs para `poc-postalis-core` | 2025-11-06 | PR #39 |
| ADR-001 atualizado | 2025-11-26 | ADR-001 |
| Transição `poc` → `main` (PRs diretos para main) | 2025-12-04–10 | PRs #55–61 |
| **Branch `develop` estabelecida (P3 inicia)** | **2025-12-23** | PRs #65–67 |
| Desenvolvimento ativo em `develop` | 2026-01 a 2026-02 | 13–14 PRs/mês |
| **Aceleração forte: 55 PRs em março** | **2026-03** | PRs #123–#248 |
| **Primeiro deploy em homologação (`hmo`)** | **2026-03-10** | Build #366 + PRs #160, #163 |
| Primeiro deploy do backend em homologação | 2026-04-24 | Build #508 |
| PR Validation pipeline adicionada (CI automático em PRs) | 2026-06-15 | Def. pipeline #17 |

**Períodos derivados dos dados (sem necessidade de confirmação para P2/P3):**

| Período | Definição | Datas (confirmadas via ADO) |
|---|---|---|
| **P1** | Legado em produção, antes da reestruturação | Até ~out/2025 |
| **P2** | POC / Transição | **23/out/2025** (ADR-001) a **23/dez/2025** |
| **P3** | CORE em desenvolvimento estruturado | **23/dez/2025** em diante |
| **P3-hmo** | CORE em homologação ativa | **10/mar/2026** em diante |

*Nota: A data de início de P1 (limite inferior) ainda depende de confirmação do tech lead
(início do sistema legado). O limite entre P2/P3 é confirmado pelos dados ADO.*

---

## 2. Repositórios CORE Postalis

| Repositório | Papel |
|---|---|
| `core_postalis_backend` | Backend Java/Spring Boot + Spring Modulith (principal) |
| `core_postalis_frontend_web` | Frontend Web Angular (Admin + Online) |
| `core_postalis_frontend_mobile` | App React Native (PoC — iOS + Android) |
| `core_postalis_arquitetura_docs` | Documentação de arquitetura |
| `core_postalis_qa` | Quality assurance |
| `core_postalis_refinamento_tecnico` | Refinamento técnico |
| `core_postalis_dev_stack` | Definição do stack de desenvolvimento |
| `core_postalis_product_owner` | Backlog / PO artifacts |
| `core_postalis_legado_postalis` | 132 MB — cópia do código legado (a confirmar: questão 4.1) |
| `core_postalis_etl_migracao_legado` | ETL migração de dados (vazio — size=0; questão 3.4) |

---

## 3. Stack Tecnológico (Nova Arquitetura)

Inferido dos títulos de work items, mensagens de PR e nomenclatura de branches.

### Backend
| Componente | Tecnologia |
|---|---|
| Framework | Spring Boot + **Spring Modulith** |
| Arquitetura | Monolito Modular com DDD |
| Padrões | Aggregates, Value Objects, Domain Events, CQRS, Event Sourcing |
| Banco de dados | **PostgreSQL** HA (Azure Database Flexible Server) + Flyway migrations |
| Cache | **Caffeine** (fase inicial) → Redis (previsto — ADR-011) |
| Mensageria | **Spring Modulith Event Publication Registry** (ADR-025; Azure Service Bus removido — ADR-024) |
| **Autenticação** | **Própria** — Spring Security + JWT interno (Access + Refresh Token Rotation) |
| Auth Admin | Office 365 / Azure AD (MSAL) **ou** CPF + Senha |
| Auth Postalis Online | CPF + Senha (exclusivo) |
| Hash de senha | **Argon2id + Pepper** (OWASP 2024 — atualizado em 24/abr/2026; era BCrypt) |
| Storage | **Azure Blob Storage** (documentos + prova de vida) |
| Segurança | Spring Security + @PreAuthorize (RBAC) |
| Testes | JUnit + ArchUnit (testes de arquitetura — WI #1223–1228, ainda em "New") |
| Monitoramento | **Azure Application Insights** |

> **Nota:** Keycloak foi avaliado (ADR-010) e descartado por YAGNI/KISS (ADR-016, dez/2025).
> Não há OAuth2/OIDC externo no sistema — toda a autenticação é gerida pelo módulo `identidade`.

### Frontend Web
| Componente | Tecnologia |
|---|---|
| Framework | **Angular** + Angular Material |
| Portais | Admin (backoffice) + Online (participante) |
| Auth Admin | MSAL (Microsoft Office 365) ou CPF + Senha |
| Auth Online | CPF + Senha |
| Estado | NgRx / Signals |

### Frontend Mobile
| Componente | Tecnologia |
|---|---|
| Framework | **React Native** |
| **Biometria / Prova de Vida** | **Regula** (substituiu ML Kit + TensorFlow Lite FaceNet) |
| Autenticação | CPF + Senha (sem OAuth2) |
| Status | POC concluída (WI #1176 "Closed"); biometria redefinida para Regula |

---

## 4. Módulos do Monolito (Bounded Contexts)

### Fonte oficial: `Backend.md` + código-fonte (`develop`) + ADR-001

**Confirmados no código-fonte** (`/src/main/java/br/org/postalis/`):

| Módulo (pacote) | Schema DB | Aggregates | Padrão |
|---|---|---|---|
| `cadastros` | `cadastros` | PublicoAlvo, Perfil, Funcionario | CQRS + Event Sourcing |
| `previdencia` | `previdencia` | Beneficio, Plano | CQRS + Event Sourcing |
| `emprestimo` | `emprestimo` | Emprestimo, Contrato | Event Sourcing |
| `identidade` | `identidade` | Usuario, Sessao | CQRS + Event Sourcing |
| `shared` | *(sem schema)* | — | Shared Kernel (infra) |

**Total: 4 módulos de negócio + 1 shared kernel**

### Hierarquia ADR-001: 3 níveis

```
Domínio (Módulo Spring Modulith)
  └── Bounded Context (Submódulo)
        └── Agregado (Feature)
              ├── domain/       (regras de negócio puras)
              ├── application/  (orquestração de casos de uso)
              └── infrastructure/ (adaptadores externos)
```

Comunicação inter-módulos: **somente via pacote `api/`** de cada módulo (Facade pattern).  
Enforcement automático: **Spring Modulith** + ArchUnit (testes de arquitetura).

### ADRs documentados (32 decisões arquiteturais)

Repositório `core_postalis_arquitetura_docs/arquitetura/ADR/` — seleção relevante:

| ADR | Título | Relevância para pesquisa |
|---|---|---|
| 001 | Monolito Modular com Spring Modulith | **Decisão central** (23/out/2025) |
| 002 | Infraestrutura Azure | Cloud provider |
| 003 | Arquitetura Orientada a Eventos | Event Sourcing/DDD |
| 005 | PostgreSQL HA Cluster | Banco de dados HA |
| 010 | Keycloak OAuth2 | Autenticação |
| 011 | Redis Cache | Cache distribuído |
| 015 | Comunicação Inter-Módulos | Isolamento entre módulos |
| 019 | Módulo Notificação | Módulo adicional (não na estrutura atual) |
| 020 | Módulo Anexos | Documentos/storage |
| 024 | Simplificação Outbox Sem Service Bus | Evolução arquitetural (removeu Azure SB) |
| 025 | Spring Modulith Event Publication Registry | Mensageria interna |
| 029 | LGPD Compliance | Conformidade de dados |
| 033 | Padrão Adapters para Integração Externa | Adapters p/ sistemas legados |
| 034 | Estratégia Playwright E2E Híbrido | Testes E2E |

**Nota ADR-024:** A simplificação "Sem Service Bus" contradiz WI #1200 (migração para Azure Service Bus).
Indica evolução: Azure Service Bus foi implementado (WI nov/2025) e depois *revertido/simplificado*
via ADR-024. Isso explica a arquitetura atual de mensageria interna pelo Spring Modulith Event Publication Registry (ADR-025).

---

## 5. Work Items (Backlog)

**Consulta WIQL** — `SELECT ... FROM WorkItems ORDER BY CreatedDate ASC` (top=200)

| Métrica | Valor | Observação |
|---|---|---|
| Total de WIs retornados | 200 | Limitado pelo teto da query; total real provavelmente maior |
| Primeiro WI | #575 — 2025-10-27 | "Criação codebase backend" (User Story) |
| Último WI capturado | #1237 — 2025-11-25 | "05. Implementar reprocessamento de DLQ" (Task) |
| Range de IDs | 575 a 1237 | IDs globais da org; gaps normais (outros projetos) |

### Estados dos WIs (amostra de 200)
| Estado | Contagem (approx.) | % |
|---|---|---|
| Closed | ~135 | ~68% |
| New | ~55 | ~28% |
| Active | ~10 | ~5% |

*Contagem aproximada via análise dos dois lotes de 100 WIs.*

### Tipos de Work Item
| Tipo | Presença |
|---|---|
| User Story | Confirmado (WIs #575, #576, #577, #839, #845, #1192…) |
| Task | Confirmado (WIs #759–1237) |
| Epic/Feature | Provável (não retornado no teto de 200; a verificar via backlog completo) |

### Observação metodológica
A query retorna apenas 200 itens e todos têm `CreatedDate` entre out/2025 e nov/2025,
sugerindo que os 200 capturados são os mais antigos (fase de planejamento/POC).
Work items mais recentes (2026) que acompanham o desenvolvimento atual não foram capturados.
Para análise comparativa com o legado, utilizar a contagem total do backlog (requere acesso
direto ao board ou query sem teto).

---

## 6. Pull Requests — `core_postalis_backend`

| Métrica | Valor |
|---|---|
| Total estimado de PRs | ~222 (IDs #9 a #430, com gaps; skip=200 retornou últimos 22) |
| Primeiro PR | #9 — 2025-10-29 ("feat: suporte à reserva matemática") |
| Último PR capturado | #430 — 2026-06-22 (Active/draft) |
| PRs na amostra mais recente (n=100) | 100 |
| — Active | 2 |
| — Completed | 88 |
| — Abandoned | 10 |

### Lead time de PRs completados (amostra n=88)
| Métrica | Valor |
|---|---|
| Mediana | **0,3 dias** (~7 horas) |
| Média | 2,7 dias |
| Máximo | 20,8 dias |

### Branches alvo dos PRs
| Branch | PRs (n=100) | % | Significado |
|---|---|---|---|
| `develop` | 92 | 92% | Integração (desenvolvimento ativo) |
| `hmo` | 4 | 4% | Homologação (deploy staging) |
| feature branches | 3 | 3% | Merges diretos entre features |
| `main` | 1 | 1% | Produção (excepcional) |

**Evolução histórica de branches-alvo:**
- Out–nov/2025 (POC): PRs targeting `poc-postalis-core` e `main`
- A partir de 2026 (desenvolvimento estruturado): PRs targeting `develop`

### PRs por mês (amostra 100 mais recentes)
| Mês | PRs |
|---|---|
| 2026-04 | 63 |
| 2026-05 | 27 |
| 2026-06 | 10 |

---

## 7. Pipelines CI/CD

### Definições de pipeline

| ID | Nome | Gatilho principal | Branch |
|---|---|---|---|
| 4 | `core_postalis_frontend_web-online` | CI (merge para `hmo`) | `hmo` |
| 5 | `core_postalis_frontend_web-admin` | CI (merge para `hmo`) | `hmo` |
| 7 | `core_postalis_backend` | CI (merge para `hmo`) + manual | `hmo`, `main` |
| 17 | `PR Validation - Backend` | CI (PR aberto/atualizado) | PR branches |

### Métricas de builds (todos os repositórios, todas as definições)

| Métrica | Valor |
|---|---|
| Total de builds registrados | **18** |
| Builds com sucesso | 18 (100%) |
| Builds com falha | 0 (0%) |
| Taxa de falha | **0%** |
| Primeiro build | 2026-03-10 (def. 4 — frontend-online → hmo) |
| Último build | 2026-06-23 (def. 17 — PR Validation) |

### Builds por definição

| Definição | Total | Sucesso | Falha | Primeiro | Último | Branch |
|---|---|---|---|---|---|---|
| Frontend-online (4) | 3 | 3 | 0 | 2026-03-10 | 2026-04-30 | `hmo` |
| Frontend-admin (5) | 3 | 3 | 0 | 2026-04-23 | 2026-04-30 | `hmo` |
| Backend (7) | 4 | 4 | 0 | 2026-04-23 | 2026-04-30 | `hmo`, `main` |
| PR Validation (17) | 8 | 8 | 0 | 2026-06-15 | 2026-06-23 | PR branches |

### Builds por mês

| Mês | Builds |
|---|---|
| 2026-03 | 1 |
| 2026-04 | 9 |
| 2026-05 | 0 |
| 2026-06 | 8 |

**Nota:** Nenhum build em maio/2026. Pode indicar pausa em deploys de homologação naquele mês
ou builds realizados fora do período de registro. A confirmar com o tech lead.

### Infraestrutura de CI
- **Agent pool:** `Azure Pipelines` (agentes hospedados pelo Azure — ID pool: 9)
- **Custo de runner:** incluído no plano Azure DevOps (sem runner próprio/self-hosted)

---

## 8. Estratégia de Branches (CORE Postalis)

```
feature/#<WI-ID>-<descricao>
         ↓  (PR)
    develop          ← integração contínua
         ↓  (PR "Promote develop → hmo")
       hmo           ← homologação (deploy automático via pipeline def. 4/5/7)
         ↓  (PR eventual)
      main           ← (produção futura / histórico)
```

**Comparativo com legado GitLab:**

| Aspecto | Legado (GitLab) | CORE Postalis (ADO) |
|---|---|---|
| Branch de integração | `develop` | `develop` |
| Branch de homologação | `stage` | `hmo` |
| Branch de produção | `master` | `main` (ainda não em prod) |
| Deploy | OpenShift image stream trigger | Azure Pipeline CI (trigger automático em `hmo`) |
| PR/MR lead time mediano | 0 dias (auto-merge) | 0,3 dias (~7 horas, revisão real) |

---

## 9. Equipe e Participantes

### Composição da equipe (fornecida pelo usuário)

| Equipe | Composição | Total |
|---|---|---|
| **Arquitetura** (fundadora do CORE) | 1 tech lead + 1 dev backend + 2 devs frontend + 1 DevOps (AWS) | **5 pessoas** |
| **Desenvolvimento geral** (atual) | Equipe de arquitetura + 2 devs backend + 1 fullstack + 1 dev frontend | **9 pessoas** |

### Participantes — lista completa (confirmada via PRs ADO + grupos GitLab)

**Fonte:** cruzamento de autores de PRs no ADO (500 PRs) com membros dos grupos
`postalisonline` e `postalisadmin` do GitLab (jun/2026).

| Nome | Email | Papel no CORE | Presença no legado (GitLab) |
|---|---|---|---|
| Fabrício Ferreira Santos | fabricio.santos@postalis.org.br | **Tech Lead** | api-reinf, api-emprestimo-gin, api-plano-cd, postalis-online2.0, reinf-frontend |
| João Vitor Pereira de Souza | joao.vitor@postalis.org.br | Fullstack | api-emprestimo-gin, api-plano-cd, postalis-online2.0, reinf-frontend |
| Abel da Rocha Martins Ferreira | abel.ferreira@postalis.org.br | DevOps / CI | devops, git-ops/scripts (infra puro) |
| Haryel Fernandes Nascimento | haryel.nascimento@postalis.org.br | Dev backend | api-plano-cd, postalis-online2.0 |
| Tharlley Maia Bertunes | tharlley.bertunes@postalis.org.br | Dev backend | api-calculo-folha, api-recadastramento, api-bps |
| Eliana Cristina de Deus Santos | eliana.santos@postalis.org.br | Dev backend/fullstack | api-emprestimo-gin, api-plano-cd, postalis-online2.0, reinf-frontend |
| Alder Pinheiro Ramos | alder.ramos@postalis.org.br | Dev (frontend/fullstack) | api-emprestimo-gin, reinf-frontend |
| Marcos Paulo Rios da Silva | marcos.silva@postalis.org.br | Dev (fullstack/frontend) | api-emprestimo-gin, api-storage, api-plano-cd, postalis-online2.0, reinf-frontend |
| Alessandro Teixeira Santos | alessandro.santos@postalis.org.br | Dev backend/fullstack | api-emprestimo-gin, reinf-frontend |
| Maria Luiza Oliveira Magarao | maria.magarao@postalis.org.br | Estagiária (front + docs) | — *(sem histórico no GitLab — recém-chegada)* |

**Fora do time CORE (identificados nos PRs ADO mas não pertencem ao time ativo):**
- Fabricio Luis Fachini Stolf (fabricio.stolf@postalis.org.br) — time legado (api-emprestimo-gin, api-reinf)
- Felipe Alves de Souza Carvalho (felipe.carvalho@postalis.org.br) — ex-backend (demitido)
- João Paulo Gonçalves da Silva (joao.silva@postalis.org.br) — ex-frontend (demitido)

**Universo elegível do survey comparativo:** **9 pessoas** (todos com experiência confirmada em ambas as arquiteturas, exceto Malu).

---

## 10. Qualidade da Gestão de Projetos

**Observação:** O ADO está significativamente melhor estruturado em comparação com o legado GitLab.
Os work items são bem documentados com cards detalhados (User Stories → Tasks hierárquicas com
numeração e títulos descritivos). As PRs seguem convenção semântica de commits (feat/fix/ci/refactor)
e referenciam WI IDs nos branch names (ex.: `#575-criar-endpoint-...`).

Contraste com legado: no GitLab, a ausência de issues rastreáveis nos repos `api-*` obrigava a
inferir toda a coordenação via pipelines e MRs. No CORE Postalis, o fluxo work item → branch →
PR → build é rastreável de ponta a ponta.

---

## 10b. Repositórios — Tamanhos e Conteúdo

| Repositório | Tamanho | Conteúdo principal |
|---|---|---|
| `core_postalis_frontend_web` | 28 MB | Angular (Admin + Online) |
| `core_postalis_refinamento_tecnico` | **292 MB** | Especificações, refinamentos, documentos de produto |
| `legado_postalis` | 132 MB | Cópia do código legado GitLab |
| `core_postalis_frontend_mobile` | 13,5 MB | React Native (iOS + Android) |
| `core_postalis_backend` | 11 MB | Spring Boot + Modulith |
| `core_postalis_product_owner` | 8,4 MB | Backlog PO, histórias de usuário |
| `core_postalis_arquitetura_docs` | 1,3 MB | ADRs, guias, onboarding, glossário, Backend.md |
| `core_postalis_refinamento_tecnico` | 292 MB | Refinamento técnico (maior repo!) |
| `core_postalis_dev_stack` | 103 KB | Definição do stack tecnológico |
| `core_postalis_qa` | 95 KB | Quality assurance |
| `core_postalis_etl_migracao_legado` | **0** | Vazio — ETL ainda não iniciado |

### Conteúdo do `core_postalis_arquitetura_docs`

```
/arquitetura/
├── ADR/              # 32 Architecture Decision Records (ADR-001 a ADR-034)
├── Backend.md        # Documentação oficial da arquitetura backend
├── Frontend-Web-Apps.md
├── Frontend-Web-Mobile.md
├── DevOps.md
├── ONBOARDING.md
├── Principios.md
├── GLOSSARIO.md
├── CHANGELOG.md
├── Guias/            # Guias internos
└── Legado/           # Documentação do sistema legado
/guias/
├── Roteiro_Cadastro_Composto.md
├── Roteiro_Cadastro_Simples.md
├── Roteiro_Job_Agendado.md
├── Roteiro_Reprocessamento.md
├── TREINAMENTO.md    # Guia de treinamento da equipe
└── avaliacao-event-sourcing-cqrs-aggregates.md
/estimativas/         # Estimativas de esforço
/treinamento/         # Material de treinamento
```

---

## 11. Limitações e Pendências

| Item | Status | Observação |
|---|---|---|
| **Datas P2/P3** | ✅ Confirmadas via ADO | P2: 23/out–23/dez/2025 \| P3: 23/dez/2025 em diante |
| **Módulos** | ✅ Confirmados via código-fonte + Backend.md | 4 módulos + shared (cadastros, previdência, empréstimo, identidade) |
| **Equipe** | ✅ Fornecida pelo usuário | 9 pessoas total; 5 na equipe de arquitetura |
| Work items (total real) | ⚠️ Query limitada a 200 WIs (apenas out–nov/2025) | Itens de 2026 não capturados — não crítico para a pesquisa |
| PRs intermediários (skip=100) | ✅ Capturado nesta sessão | Cobre nov/2025 a abr/2026 |
| Deploy frequency (mai/2026) | ⚠️ Zero builds registrados em mai/2026 | Confirmar com tech lead se houve pause intencional |
| **Data início P1** (limite inferior) | ⚠️ Pendente | Questão 3.1 — quando o sistema legado entrou em produção |
| Custo de nuvem | ⚠️ Não coletado | Questões 5.1–5.3 das Perguntas ao Tech Lead |
| Branches backend (lista completa) | ⚠️ Erro MCP na coleta | Re-tentar em sessão futura se necessário |
| ADR-024 vs WI #1200 | ⚠️ Contradição aparente | Azure Service Bus implementado (nov/2025) e depois simplificado (ADR-024) — confirmar estado atual com tech lead |

---

*Coleta realizada via Azure DevOps MCP tools + WIQL queries.*  
*Todos os dados são observacionais (read-only) — nenhuma alteração foi feita no projeto.*
