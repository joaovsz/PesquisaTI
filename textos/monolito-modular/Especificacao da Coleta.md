# Especificação da Coleta

Data do registro: 2026-06-21

## Finalidade

Este documento fecha a primeira versão do desenho operacional da coleta para a
pesquisa sobre reestruturação arquitetural entre microsserviços e monólito
modular. Ele organiza o que já está metodologicamente definido, o que deve ser
confirmado com dados corporativos reais e quais decisões destravam a próxima
etapa da pesquisa.

Este documento não substitui o protocolo metodológico, o questionário, o TCLE
nem o dicionário de dados. Sua função é amarrar o escopo da coleta para que
esses artefatos possam ser finalizados sem ambiguidade.

## Status

- desenho do estudo: definido;
- lógica comparativa: definida;
- unidade de análise: definida em nível operacional;
- população-alvo do survey: definida;
- variáveis candidatas: definidas;
- inventário real dos campos corporativos: pendente de confirmação;
- datas exatas dos períodos: pendentes de confirmação.

## Desenho Operacional Adotado

A pesquisa será conduzida como estudo de caso corporativo de métodos mistos com
desenho convergente, articulado em três eixos:

1. diagnóstico operacional e econômico da arquitetura anterior em produção;
2. avaliação estrutural e de entrega da nova arquitetura em teste/homologação;
3. survey com profissionais que tiveram contato direto com uma ou ambas as
   soluções.

As duas arquiteturas não serão tratadas como ambientes equivalentes. A
arquitetura anterior possui histórico operacional em produção. A nova solução
ainda não possui janela suficiente para sustentar alegações sobre custo,
disponibilidade ou incidentes em produção.

As fontes técnicas também são distintas entre os dois contextos. A arquitetura
anterior deverá ser observada principalmente a partir dos repositórios e
artefatos históricos disponíveis no GitLab, enquanto a nova arquitetura deverá
ser observada principalmente a partir dos repositórios, pipelines e work items
mantidos no Azure DevOps.

Ainda assim, a dimensão econômica permanece central na pesquisa. O custo mais
baixo observado na nova arquitetura em ambientes de teste e homologação pode ser
tratado como um dos fatores que motivaram a reestruturação. Metodologicamente,
esse achado deverá ser apresentado como evidência de motivação e de potencial
econômico inicial, e não como comprovação definitiva de redução de custo
operacional em produção.

## 1. Marco e Períodos da Reestruturação

### Marco da reestruturação

O marco analítico da reestruturação deverá ser definido pela primeira evidência
corporativa verificável de transição arquitetural. A prioridade para fixar esse
marco é:

1. criação formal de épico, iniciativa ou programa da nova arquitetura;
2. criação do repositório principal ou dos primeiros módulos da nova solução;
3. primeiro pipeline funcional da nova arquitetura;
4. primeiro ciclo de homologação utilizável da nova solução.

O documento metodológico final deverá registrar a data exata do marco com base
em fonte auditável.

### Períodos operacionais

Enquanto a data exata não for fixada, a coleta deverá seguir esta estrutura:

| Período | Definição analítica | Finalidade principal |
|---|---|---|
| P1 - Arquitetura anterior em produção | Janela histórica anterior ao marco da reestruturação, preferencialmente de 6 a 12 meses | medir custo, fluxo, incidentes, bugs, retrabalho, pipelines e coordenação operacional |
| P2 - Transição arquitetural | Intervalo entre o marco da reestruturação e o início de uma rotina estável de homologação da nova solução | registrar esforço de migração, coexistência de soluções, dependências e sobreposição de trabalho |
| P3 - Nova arquitetura em teste/homologação | Janela em que a nova solução já possui estrutura modular, build e testes utilizáveis, mas ainda não opera em produção | avaliar clareza modular, dependências internas, build, testes, percepção da equipe e indícios econômicos preliminares |

### Regras para fechar as datas

- P1 deve ter extensão suficiente para evitar leitura pontual de um mês atípico.
- P2 pode ser mais curto que P1 se a transição tiver poucos marcos observáveis.
- P3 não precisa ter a mesma duração de P1, porque sua análise não será
  apresentada como equivalência operacional plena.
- Se não houver base confiável para um comparativo antes/depois robusto, a
  pesquisa deverá assumir explicitamente uma análise de fatores durante a
  reestruturação, e não uma comparação causal forte.

## 2. Sistemas, Módulos e Serviços Incluídos

### Unidade de análise

A unidade de análise da pesquisa será o sistema corporativo reestruturado,
observado em quatro níveis complementares:

1. sistema como caso principal;
2. serviços da arquitetura anterior;
3. módulos da nova arquitetura;
4. períodos de trabalho associados à reestruturação.

### Escopo mínimo recomendado

Devem ser incluídos apenas elementos com vínculo direto ao caso estudado:

- serviços da arquitetura anterior que implementam funcionalidades do sistema
  analisado;
- repositórios e pipelines históricos da arquitetura anterior disponíveis no
  GitLab;
- repositórios e pipelines diretamente ligados a esses serviços;
- módulos da nova arquitetura que substituem, agregam ou reorganizam essas
  funcionalidades;
- repositórios, pipelines e work items da nova arquitetura disponíveis no Azure
  DevOps;
- itens de trabalho vinculados à manutenção, evolução, correção e implantação do
  sistema analisado.

### Exclusões recomendadas

Devem ficar fora do escopo:

- sistemas corporativos não relacionados ao caso;
- atividades administrativas sem vínculo com o sistema analisado;
- work items genéricos sem vínculo rastreável com o sistema;
- custos corporativos globais sem regra confiável de alocação;
- dados individuais de produtividade de pessoas.

### Regra de anonimização estrutural

No texto final, os elementos deverão ser apresentados como:

- Sistema Alfa;
- Serviço A, Serviço B, Serviço C;
- Módulo A, Módulo B, Módulo C;
- Pipeline A, Pipeline B;
- Equipe 1 ou agrupamento por função.

## 3. População e Amostra do Survey

### População elegível

A população do survey deverá incluir profissionais com contato direto e recente
com pelo menos uma das soluções no sistema estudado:

- desenvolvimento;
- QA/testes;
- análise de sistemas ou negócio;
- implantação/infraestrutura/DevOps;
- suporte ou manutenção;
- liderança técnica, coordenação ou gestão.

### Critérios de inclusão

- ter atuado diretamente na arquitetura anterior, na nova arquitetura ou em
  ambas;
- ter participado de desenvolvimento, teste, análise, suporte, manutenção,
  implantação ou coordenação relacionados ao sistema;
- aceitar participar voluntariamente do survey anonimizado.

### Critérios de exclusão

- pessoas sem contato direto com o sistema estudado;
- perfis que só conheceram o caso por relato indireto;
- respostas incompletas sem bloco mínimo de triagem;
- respostas duplicadas, quando tecnicamente identificáveis sem violar o
  anonimato.

### Estratégia de amostragem

A estratégia recomendada é censo dos elegíveis, e não amostragem probabilística,
porque o universo corporativo tende a ser pequeno e conhecido.

As respostas deverão ser analisadas por grupos de experiência:

1. contato com a arquitetura anterior;
2. contato com a nova arquitetura;
3. contato com ambas;
4. sem contato suficiente para avaliação, caso a triagem permita essa resposta.

### Variáveis mínimas de triagem

Antes das perguntas principais, o survey deverá registrar:

- contato com a arquitetura anterior, nova ou ambas;
- tipo de participação no sistema;
- tempo aproximado de contato com o caso em faixas amplas, se isso não elevar o
  risco de identificação indireta.

Não devem ser coletados nome, e-mail, cargo exato, senioridade detalhada nem
combinações que permitam identificar uma pessoa específica.

## 4. Inventário dos Campos Disponíveis no Azure DevOps e Custos de Nuvem

Antes da extração, a coleta deve assumir explicitamente a divisão de fontes:

- GitLab: evidências estruturais e históricas da arquitetura anterior;
- Azure DevOps: evidências estruturais, de fluxo e de trabalho da nova
  arquitetura;
- custos de nuvem: evidências econômicas agregadas dos ambientes autorizados;
- survey: evidências perceptivas dos profissionais.

## 4.0 GitLab

Como a arquitetura anterior está armazenada no GitLab, a coleta deve prever um
inventário mínimo também para essa fonte, ainda que parte da análise quantitativa
principal permaneça concentrada no Azure DevOps.

| Bloco | Campo ou artefato candidato | Uso na pesquisa | Status atual |
|---|---|---|---|
| Repositório | nome anonimizado do projeto | mapear quantidade de serviços e unidades de código | confirmar |
| Repositório | data de criação | contextualização histórica | confirmar |
| Repositório | branches principais | organização de manutenção | confirmar |
| Repositório | commits por período | evidência complementar de atividade | confirmar |
| Repositório | merge requests, se disponíveis | coordenação e revisão | confirmar |
| CI/CD | pipelines/jobs históricos | complexidade e estabilidade operacional | confirmar |
| Deploy | evidências de publicação por ambiente | unidades implantáveis e frequência | confirmar |
| Documentação | READMEs, diagramas e convenções | mapear fronteiras e dependências | confirmar |

### Regras para uso do GitLab

- priorizar evidências agregadas e estruturais da arquitetura anterior;
- evitar extrair conteúdo sensível de commits, descrições e comentários;
- usar nomes anonimizados de projetos, serviços e pipelines;
- se o GitLab não oferecer campos comparáveis aos do Azure DevOps, registrar a
  assimetria metodológica em vez de forçar equivalência artificial.

## 4.1 Azure DevOps

O inventário abaixo define os campos mínimos que valem a pena confirmar. A
coleta final só deve usar campos realmente disponíveis, consistentes e
reprodutíveis.

| Bloco | Campo candidato | Uso na pesquisa | Status atual |
|---|---|---|---|
| Work item | `id` | chave técnica interna para deduplicação | confirmar |
| Work item | `work_item_type` | separar bug, tarefa, história, dívida técnica e outros | confirmar |
| Work item | `state` | identificar fluxo e fechamento | confirmar |
| Work item | `created_date` | séries temporais e lead time | confirmar |
| Work item | `closed_date` ou equivalente | ciclo e tempo de resolução | confirmar |
| Work item | `area_path` | agrupamento por sistema, módulo ou serviço | confirmar |
| Work item | `iteration_path` | vínculo com ciclos de trabalho | confirmar |
| Work item | `tags` | classificar manutenção, hotfix, incidente, dívida técnica | confirmar |
| Work item | `parent_id` ou vínculo hierárquico | rastrear relação entre item e épico/feature | confirmar |
| Work item | `reopened_count` ou evidência equivalente | retrabalho | confirmar |
| Work item | `assigned_to` | não usar no dataset analítico; apenas verificar completude da base | confirmar |
| Pull request | `pr_id` | deduplicação | confirmar |
| Pull request | `repository` | agregação por serviço ou módulo | confirmar |
| Pull request | `created_date` | tempo de aprovação e fluxo | confirmar |
| Pull request | `closed_date` ou `completed_date` | tempo de aprovação e merge | confirmar |
| Pull request | `status` | estabilidade do fluxo de revisão | confirmar |
| Pull request | `reviewer_count` ou eventos de revisão | coordenação e aprovação | confirmar |
| Pipeline/build | `pipeline_id` | deduplicação | confirmar |
| Pipeline/build | `definition_name` | relacionar pipeline a serviço ou módulo | confirmar |
| Pipeline/build | `run_date` | séries temporais | confirmar |
| Pipeline/build | `duration` | custo operacional de build/teste | confirmar |
| Pipeline/build | `status/result` | falhas e estabilidade | confirmar |
| Pipeline/build | `branch` | filtrar execuções relevantes | confirmar |
| Release/deploy | `environment` | separar teste, homologação e produção | confirmar |
| Release/deploy | `deployment_date` | frequência de implantação | confirmar |
| Release/deploy | `deployment_result` | estabilidade operacional | confirmar |

### Regras para uso dos campos do Azure DevOps

- títulos e descrições textuais só devem ser extraídos se forem indispensáveis;
  se isso ocorrer, devem ficar fora do repositório e servir apenas para
  classificação manual controlada;
- nomes de pessoas não devem entrar no dataset analítico;
- `area_path`, repositório e pipeline deverão ser anonimizados antes da redação;
- campos ausentes ou inconsistentes devem ser registrados no dicionário de dados.

## 4.2 Custos de nuvem

| Categoria | Campo candidato | Uso na pesquisa | Status atual |
|---|---|---|---|
| Período | mês/competência | série temporal de custo | confirmar |
| Agrupamento | sistema, aplicação, tag, centro de custo ou categoria equivalente | recorte do caso estudado | confirmar |
| Infraestrutura | compute | custo agregado de processamento | confirmar |
| Infraestrutura | storage | custo agregado de armazenamento | confirmar |
| Infraestrutura | database | custo agregado de banco de dados | confirmar |
| Infraestrutura | network | custo agregado de rede | confirmar |
| Total | custo mensal agregado | leitura econômica principal | confirmar |
| Índice | custo relativo por período | alternativa a valor bruto | confirmar |

### Regras para uso dos custos

- priorizar valores agregados por mês e categoria;
- se houver restrição para valores absolutos, usar índice base 100, percentual ou
  faixas;
- não misturar custo da arquitetura anterior com custo corporativo alheio ao
  sistema estudado;
- registrar separadamente custos da arquitetura anterior em produção e custos da
  nova arquitetura em teste/homologação;
- quando houver comparação entre os dois contextos, tratá-la explicitamente como
  comparação entre ambientes com regimes operacionais distintos;
- usar a diferença de custo observada em homologação/teste como evidência de
  motivação da reestruturação e de potencial econômico, sem extrapolar esse
  resultado para produção;
- se a alocação por sistema não for confiável, tratar o dado apenas como
  evidência contextual e não como comparação central.

## 5. Tabela Final de Variáveis, Fórmulas e Fontes

| Dimensão | Variável | Definição operacional | Fórmula ou regra | Fonte principal |
|---|---|---|---|---|
| Estrutura | quantidade de serviços antigos | número de serviços diretamente ligados ao sistema anterior | contagem simples | documentos internos |
| Estrutura | quantidade de repositórios antigos no GitLab | número de repositórios vinculados à arquitetura anterior | contagem simples | GitLab |
| Estrutura | quantidade de módulos novos | número de módulos explicitamente definidos na nova solução | contagem simples | documentos internos |
| Estrutura | quantidade de repositórios novos no Azure DevOps | número de repositórios vinculados à nova arquitetura | contagem simples | Azure DevOps |
| Estrutura | unidades implantáveis | quantidade de pipelines/deployables do caso | contagem simples | Azure DevOps/pipelines |
| Fluxo | lead time | tempo entre criação e conclusão do item | `closed_date - created_date` | Azure DevOps |
| Fluxo | cycle time | tempo entre início efetivo e conclusão, se houver campo confiável | regra dependente do fluxo real | Azure DevOps |
| Fluxo | frequência de deploy | quantidade de implantações por período | contagem por mês | Azure DevOps/releases |
| Qualidade | bugs | volume de bugs por período | contagem por mês/tipo | Azure DevOps |
| Qualidade | retrabalho | itens reabertos ou correções repetidas | contagem ou percentual sobre total de itens | Azure DevOps |
| Qualidade | falhas de pipeline | execuções com resultado de falha | contagem e percentual por período | Azure DevOps/pipelines |
| Operação | incidentes/hotfixes | ocorrências ligadas a correção urgente | contagem por período, se rastreável | Azure DevOps/documentos |
| Coordenação | alterações atravessando múltiplos repositórios | mudança que exige trabalho em mais de um repositório/serviço | contagem amostral ou indicador documental | Azure DevOps/documentos |
| Coordenação | tempo de aprovação de PR | esforço de revisão e coordenação | `completed_date - created_date` | Azure DevOps |
| Econômica | custo mensal agregado | custo total autorizado do caso por competência | soma mensal | dados de nuvem |
| Econômica | custo por categoria | distribuição entre compute, storage, database e network | soma por categoria | dados de nuvem |
| Econômica | diferença relativa de custo entre legado e nova solução | contraste entre custo do ambiente antigo em produção e custo da nova solução em homologação/teste | índice, percentual ou razão, com ressalva de não equivalência operacional | dados de nuvem |
| Survey - anterior | complexidade de localizar responsabilidade | percepção sobre identificação do serviço responsável | escala Likert | survey |
| Survey - anterior | dependência entre repositórios | percepção sobre mudanças cruzadas | escala Likert/frequência | survey |
| Survey - anterior | dificuldade de diagnóstico | percepção sobre troubleshooting | escala Likert | survey |
| Survey - anterior | coordenação por banco compartilhado | percepção sobre impacto de mudanças no banco | escala Likert | survey |
| Survey - nova | clareza de fronteiras modulares | percepção sobre responsabilidades dos módulos | escala Likert | survey |
| Survey - nova | compreensibilidade das dependências | percepção sobre entendimento das relações internas | escala Likert | survey |
| Survey - nova | facilidade de build e testes | percepção sobre execução da solução nova | escala Likert | survey |
| Survey - nova | contenção de mudanças em um módulo | percepção sobre isolamento das alterações | escala Likert/frequência | survey |
| Qualitativa | principal dificuldade percebida | relato aberto do problema dominante | codificação temática | survey aberto |
| Qualitativa | principal facilitador percebido | relato aberto do aspecto que mais ajuda | codificação temática | survey aberto |

## Critérios Mínimos de Qualidade dos Dados

Um conjunto de dados só deverá entrar na análise principal quando atender, no
mínimo, aos critérios abaixo:

- período claramente identificável;
- regra reproduzível de extração;
- baixo risco de duplicidade não tratada;
- anonimização viável;
- cobertura suficiente para comparação descritiva;
- rastreabilidade entre métrica e pergunta de pesquisa.

Campos com cobertura fraca ou regra ambígua podem aparecer apenas como evidência
secundária, com limitação explícita.

## Nota de Interpretação Econômica

Se a nova arquitetura apresentar custo significativamente menor em homologação e
teste do que a arquitetura anterior, esse resultado poderá ser usado para
sustentar que a dimensão econômica participou da decisão de reestruturação.
Mesmo assim, a redação final deverá evitar afirmações como "a nova arquitetura é
mais barata em produção" enquanto não houver operação produtiva comparável.

## Decisões Destravadas por Este Documento

Este documento permite avançar para:

1. versão final da metodologia;
2. questionário com blocos distintos para arquitetura anterior e nova;
3. TCLE;
4. plano de extração do Azure DevOps;
5. template de custos de nuvem;
6. dicionário de dados;
7. cronograma e pré-teste.

## Próxima Ação Recomendada

A próxima ação prática é transformar este documento em execução operacional, na
seguinte ordem:

1. confirmar as datas exatas de P1, P2 e P3;
2. confirmar quais `work item types`, pipelines e ambientes realmente existem;
3. montar o questionário a partir das dimensões já fechadas;
4. criar o dicionário de dados com regras para ausentes, duplicidade e
   anonimização;
5. preparar o pré-teste.
