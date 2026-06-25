# Inventário GitLab — Arquitetura Anterior (Microsserviços)

Data da coleta: 2026-06-25

## Fonte e Escopo

- Instância: gitlab.postalis.org.br
- Grupos analisados: `postalisonline` e `postalisadmin`
- Critério de inclusão: repositórios com prefixo `api-` ativos desde setembro de 2025
- Total de projetos `api-*` no GitLab: 44
- Projetos neste inventário (ativos desde set/2025): 22

## Marco da Reestruturação — Confirmado via Azure DevOps

O projeto **CORE Postalis** foi criado no Azure DevOps com atividade inicial registrada
em **setembro de 2025** (project lastUpdateTime: 2025-09-18). Os primeiros commits no
repositório `core_postalis_backend` foram identificados em **29-30 de outubro de 2025**,
no branch `poc-postalis-core`, confirmando a natureza inicial de prova de conceito. O
primeiro épico formal foi criado em **01 de dezembro de 2025**.

Com base nesses dados, a estimativa atual dos períodos é:

| Período | Intervalo estimado | Definição |
|---|---|---|
| P1 | 2024-11-01 a ~2025-12-31 | Arquitetura anterior (microsserviços) em produção |
| P2 | ~jan/2026 | Transição — criação do time de arquitetura e POC AWS + ADO |
| P3 | ~fev/2026 em diante | Nova arquitetura em homologação estruturada |

**Pendente de confirmação com o tech lead:** o marco exato (mês/ano) da criação do
time de arquitetura no ADO e da POC com ambiente AWS + Azure DevOps — informado como
"virada de ano", possivelmente dez/2025–jan/2026. As datas dos períodos serão revisadas
após essa confirmação.

Para as métricas do GitLab neste inventário, os dados foram coletados com recorte
provisório nov/2024–set/2025 (P1) e out/2025 em diante (P2/P3).

## Nota Metodológica sobre Contagem de Commits

A coluna `commits_total` provém do campo `statistics.commit_count` da API do GitLab, que
considera apenas o branch padrão (`master`). As colunas `commits_P1` e `commits_P23`
foram obtidas via paginação com filtro de data e flag `all=true` (todos os branches), o
que pode gerar soma superior ao total. Essa assimetria deve ser registrada no dicionário
de dados e tratada como evidência complementar, não como série comparável direta.

## Tabela de Inventário

| ID | Projeto | Últ. atividade | Branches | Commits total | Commits P1 | Commits P23 | MRs | Pipelines |
|---|---|---|---|---|---|---|---|---|
| 29 | postalisonline/web-support | 2026-06-10 | 57 | 713 | 13 | 61 | 5 | 94 |
| 31 | postalisadmin/api-calculo-folha | 2026-06-25 | 6 | 950 | 177 | 191 | 116 | 328 |
| 99 | postalisadmin/api-emprestimo-gin | 2026-06-25 | 54 | 1919 | 728 | 1906 | 589 | 1976 |
| 23 | postalisonline/api-lg-ferias | 2026-06-25 | 4 | 19 | 15 | 18 | 1 | 43 |
| 40 | postalisonline/api-lg-servico-colaborador | 2026-06-24 | 6 | 83 | 29 | 7 | 3 | 37 |
| 47 | postalisonline/api-boleto | 2026-06-23 | 29 | 345 | 89 | 60 | 33 | 140 |
| 43 | postalisonline/api-reinf | 2026-06-19 | 31 | 1203 | 13 | 583 | 116 | 294 |
| 26 | postalisonline/api-emprestimo | 2026-05-08 | 10 | 268 | 171 | 121 | 102 | 236 |
| 51 | postalisonline/api-lg-contrato-trabalho | 2026-04-30 | 5 | 39 | 17 | 4 | 1 | 31 |
| 27 | postalisonline/api-lg-lancamento-valor | 2026-04-20 | 7 | 153 | 31 | 12 | 4 | 55 |
| 50 | postalisonline/api-lg-integracao-contabil | 2026-04-20 | 9 | 83 | 15 | 6 | 1 | 23 |
| 56 | postalisonline/api-beneficio | 2026-04-17 | 13 | 96 | 4 | 11 | 4 | 26 |
| 67 | postalisonline/api-comprovante | 2026-04-16 | 15 | 106 | 11 | 25 | 9 | 32 |
| 46 | postalisonline/api-recadastramento | 2026-04-15 | 25 | 630 | 7 | 25 | 7 | 30 |
| 39 | postalisonline/api-dadoscadastrais | 2026-04-10 | 57 | 515 | 88 | 15 | 17 | 97 |
| 68 | postalisonline/api-contracheque | 2026-04-10 | 7 | 91 | 9 | 16 | 7 | 28 |
| 63 | postalisonline/api-carimbo-tempo | 2026-04-10 | 8 | 65 | 7 | 5 | 3 | 19 |
| 36 | postalisonline/api-bps | 2026-04-10 | 7 | 141 | 22 | 8 | 5 | 31 |
| 45 | postalisonline/api-storage | 2026-04-10 | 21 | 0* | 4 | 16 | 6 | 24 |
| 1 | postalisonline/api-sms | 2026-04-10 | 9 | 167 | 20 | 3 | 3 | 58 |
| 55 | postalisonline/api-atendimento | 2026-04-02 | 19 | 64 | 10 | 11 | 3 | 26 |
| 30 | postalisonline/api-lg-recibo-pagamento | 2025-11-12 | 3 | 110 | 37 | 1 | 1 | 42 |

*api-storage: statistics retornou 0; dado ausente, registrar no dicionário como campo inconsistente.

## Destaque: web-support

O projeto `postalisonline/web-support` (ID 29) é tratado como biblioteca compartilhada do
backend de microsserviços, englobando múltiplas APIs e funções reutilizadas pelos demais
serviços. Sua atividade em P23 (61 commits) é cerca de 4,7× maior do que em P1 (13
commits), o que pode indicar atualização ou manutenção acelerada durante o período de
transição arquitetural. Merece análise qualitativa de quais mudanças foram introduzidas
nesse período.

Campos coletados alinhados à tabela 4.0 do documento de especificação:
- nome do projeto: confirmado
- data de criação: majoritariamente 2024-11-22/23 (importação em lote ao GitLab)
- branches principais: contagem confirmada
- commits por período: confirmado com limitação metodológica registrada acima
- merge requests: confirmado via `X-Total` com `state=all`
- pipelines/jobs históricos: confirmado via `X-Total`

## Projetos de Alta Atividade (candidatos a maior profundidade de análise)

| Projeto | Critério de destaque |
|---|---|
| api-emprestimo-gin | Maior volume: 1919 commits, 589 MRs, 1976 pipelines; 54 branches |
| api-calculo-folha | Alto volume: 950 commits, 116 MRs, 328 pipelines |
| api-reinf | Alto volume P23: 583 commits pós-set/2025, 116 MRs, 294 pipelines |
| api-emprestimo | Alto volume MRs: 102 MRs, 236 pipelines |
| api-dadoscadastrais | 515 commits, 57 branches, 97 pipelines |
| web-support | Biblioteca central: 713 commits, 57 branches, 94 pipelines |

## Taxa de Falha de Pipelines por Período

| Projeto | ok P1 | fail P1 | % falha P1 | ok P23 | fail P23 | % falha P23 | Tendência |
|---|---|---|---|---|---|---|---|
| api-emprestimo-gin | 360 | 203 | 36,1% | 1243 | 142 | 10,3% | ↓ melhora |
| api-calculo-folha | 16 | 115 | 87,8% | 1 | 191 | 99,5% | ↑ piora (possível abandono) |
| api-reinf | 15 | 2 | 11,8% | 176 | 23 | 11,6% | → estável |
| api-emprestimo | 38 | 107 | 73,8% | 61 | 3 | 4,7% | ↓ melhora |
| api-boleto | 25 | 31 | 55,4% | 31 | 7 | 18,4% | ↓ melhora |
| web-support | 9 | 12 | 57,1% | 44 | 9 | 17,0% | ↓ melhora |
| api-dadoscadastrais | 54 | 16 | 22,9% | 10 | 6 | 37,5% | ↑ piora |
| api-contracheque | 10 | 2 | 16,7% | 7 | 5 | 41,7% | ↑ piora |
| api-comprovante | 7 | 1 | 12,5% | 14 | 4 | 22,2% | ↑ piora leve |
| api-lg-recibo-pagamento | 23 | 4 | 14,8% | 0 | 0 | - | inativo P23 |
| api-sms | 16 | 21 | 56,8% | 2 | 2 | 50,0% | → estável alto |
| api-lg-ferias | 28 | 1 | 3,4% | 6 | 1 | 14,3% | ↑ piora leve |
| api-lg-lancamento-valor | 24 | 4 | 14,3% | 10 | 3 | 23,1% | ↑ piora leve |
| api-batch | 0 | 6 | 100,0% | 0 | 0 | - | sem sucesso P1 |
| api-bps | 14 | 6 | 30,0% | 4 | 5 | 55,6% | ↑ piora |
| api-recadastramento | 8 | 2 | 20,0% | 10 | 3 | 23,1% | → estável |
| api-carimbo-tempo | 9 | 0 | 0,0% | 5 | 3 | 37,5% | ↑ piora |
| api-beneficio | 8 | 0 | 0,0% | 5 | 8 | 61,5% | ↑ piora |
| api-plano-cd | 32 | 10 | 23,8% | 381 | 70 | 15,5% | ↓ melhora |
| api-e-cartas | 0 | 0 | - | 2 | 4 | 66,7% | novo (criado set/2025) |

Nota: P1 = 2024-11-01 a 2025-08-31; P23 = 2025-09-01 em diante.
Projetos com falha persistente ou crescente em P23 podem indicar manutenção reduzida
durante o período de transição (atenção de equipe deslocada para o CORE).

## Lead Time de Merge Requests (created → merged)

| Projeto | n MRs P1 | mediana P1 | média P1 | n MRs P23 | mediana P23 | média P23 |
|---|---|---|---|---|---|---|
| api-emprestimo-gin | 115 | 0,0 dias | 0,2 dias | 418 | 0,0 dias | 0,1 dias |
| api-calculo-folha | 52 | 0,0 dias | 0,0 dias | 63 | 0,0 dias | 0,0 dias |
| api-reinf | 0 | - | - | 107 | 0,0 dias | 0,1 dias |
| api-emprestimo | 54 | 0,0 dias | 0,3 dias | 44 | 0,0 dias | 0,0 dias |
| api-boleto | 12 | 0,0 dias | 0,1 dias | 17 | 0,0 dias | 0,1 dias |
| api-plano-cd | 8 | 0,1 dias | 0,4 dias | 94 | 0,0 dias | 0,3 dias |

Interpretação: mediana de 0 dias indica merges feitos no mesmo dia da abertura do MR.
O processo de revisão de código no legado não registra tempo de aprovação formal nos
MRs — ou os MRs são abertos e fechados automaticamente pelo pipeline. Isso limita o uso
de `tempo de aprovação de PR` como indicador de coordenação para o legado. Deve ser
registrado como limitação metodológica no dicionário de dados.

## Stages de CI/CD e Deploy no Legado

Os jobs de CI/CD dos projetos de maior atividade apresentam os seguintes stages:

```
api-emprestimo-gin:  checar_projeto → build_java → build_image → 3scale
api-calculo-folha:   checar_projeto → build_java → build → build_image → 3scale → test
api-reinf:           checar_projeto → build_java → build_image → 3scale
api-emprestimo:      checar_projeto → build_java → build_image → 3scale
```

**Não existe stage explícito de deploy** nos pipelines do GitLab. O stage `3scale`
registra ou atualiza a API no gateway 3scale (API Manager), enquanto `build_image`
publica a imagem Docker no registry. O deploy efetivo ao ambiente de produção ocorre
por mecanismo externo ao GitLab, o que explica os 0 registros na API de `environments`
e `deployments`.

Consequência para a coleta: a dimensão **frequência de deploy** (seção 5 do documento
de especificação) não pode ser obtida via GitLab para a arquitetura anterior. Fontes
alternativas a investigar: logs do 3scale, registros de infraestrutura, ou relato da
equipe no survey.

## Limitações Documentadas para o Dicionário de Dados

| Campo | Limitação |
|---|---|
| commits_total vs commits_P1+P23 | Fontes distintas (branch padrão vs. all branches); soma pode exceder total |
| frequência de deploy | Não rastreável via GitLab; deploy feito fora do CI/CD registrado |
| lead time de MR | Mediana 0 dias — revisão não registrada formalmente ou merges automáticos |
| api-storage commit_count | statistics retornou 0; campo ausente |
| datas de criação dos projetos | Todos criados em 2024-11-22/23 (importação em lote); data real desconhecida |
| api-cobranca-cdl, api-rfb, outros | Pipelines = 0; projetos potencialmente inativos ou com CI externo |

## Frequência de Pipelines por Branch (Fluxo de Deploy)

O padrão de branches observado confirma um **GitFlow** com três ambientes:

```
develop  →  stage (homologação)  →  master (produção)
```

Alguns projetos usam também `ajustes_homologacao` para correções diretas em homologação.

| Projeto | Branch | Média P1 (pipes/mês) | Média P23 (pipes/mês) | Tendência |
|---|---|---|---|---|
| api-emprestimo-gin | develop | 14,1 | 44,4 | ↑ acelerou muito |
| api-emprestimo-gin | stage | 1,1 | 3,0 | ↑ acelerou |
| api-emprestimo-gin | master | 0,2 | 0,0 | parou em produção |
| api-calculo-folha | develop | 5,4 | 6,7 | → estável |
| api-calculo-folha | master | 3,8 | 6,6 | ↑ acelerou |
| api-reinf | develop | 1,0 | 1,0 | → estável |
| api-reinf | stage | 0,4 | 3,9 | ↑ acelerou muito |
| api-reinf | master | 0,5 | 8,7 | ↑ acelerou muito |
| api-emprestimo | develop | 3,5 | 1,8 | ↓ desacelerou |
| api-emprestimo | stage | 0,7 | 1,8 | ↑ acelerou |
| api-emprestimo | master | 2,2 | 1,4 | ↓ desacelerou leve |
| api-boleto | develop | 2,0 | 0,1 | ↓ praticamente parou |
| api-boleto | stage | 1,2 | 1,2 | → estável |
| api-boleto | master | 3,4 | 1,0 | ↓ desacelerou |
| reinf-frontend | develop | 2,2 | 19,4 | ↑ explodiu em P23 |
| reinf-frontend | master | 0,0 | 2,0 | novo em P23 |
| api-plano-cd | develop | 0,5 | 10,2 | ↑ acelerou muito |

P1 = nov/2024–set/2025 (11 meses); P23 = out/2025–jun/2026 (9 meses).

**Interpretação:** O legado não foi abandonado. `api-reinf`, `reinf-frontend` e `api-plano-cd`
aceleraram expressivamente em P23. O `api-emprestimo-gin` cresceu muito em `develop` mas
parou no `master` — possível refatoração profunda sem merge para produção. O `api-boleto`
desacelerou. O branch `stage` confirma a existência de um ambiente de homologação, mas sem
rastreamento formal de deployment via API do GitLab.

## Próxima Ação Recomendada

Iniciar o inventário do Azure DevOps (CORE Postalis) seguindo a seção 4.1 do documento
de especificação: work items, pull requests, pipelines e releases dos repositórios
`core_postalis_backend` e `core_postalis_arquitetura_docs`.
