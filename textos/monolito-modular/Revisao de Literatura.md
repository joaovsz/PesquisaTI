# Revisão de Literatura

## 2 Revisão de Literatura

Este capítulo organiza a base teórica da pesquisa a partir de cinco eixos: arquitetura de microsserviços, limitações dos microsserviços, banco de dados compartilhado, monólito modular e trade-offs arquiteturais. A revisão é temática, e não organizada artigo por artigo, para sustentar a análise posterior das métricas de processo, dos documentos arquiteturais e da percepção dos profissionais envolvidos no estudo de caso.

O corpus inicial considera publicações entre 2021 e 2026, registradas na matriz de literatura da pesquisa. Foram priorizados estudos empíricos, revisões, modelos de decisão arquitetural e trabalhos recentes sobre microsserviços, monólito modular, gerenciamento de dados, DevOps, dívida técnica e custos de infraestrutura. A literatura disponível cobre bem a complexidade operacional dos microsserviços e os critérios de decisão arquitetural, mas apresenta menor cobertura sobre reestruturações no sentido inverso, isto é, de microsserviços para monólito modular, especialmente em sistemas corporativos com banco de dados compartilhado.

### 2.1 Arquitetura de Microsserviços

A arquitetura de microsserviços é caracterizada pela decomposição de uma aplicação em serviços menores, orientados a capacidades de negócio e executados de forma independente. Em termos conceituais, essa abordagem busca reduzir o tamanho das unidades de desenvolvimento, implantação e manutenção, permitindo que cada serviço evolua com maior autonomia. Entre os benefícios esperados estão escalabilidade independente, flexibilidade tecnológica, isolamento de falhas, entregas mais frequentes e maior alinhamento entre equipes e domínios de negócio.

Waseem et al. (2023) observam que os microsserviços são frequentemente adotados para lidar com limitações de sistemas monolíticos, principalmente em cenários que exigem evolução contínua, escalabilidade e independência entre partes da aplicação. Vale et al. (2022), ao investigar padrões de microsserviços e seus efeitos sobre atributos de qualidade, reforçam que os benefícios dessa arquitetura dependem de decisões concretas de design, como decomposição adequada, comunicação entre serviços, estratégias de persistência, observabilidade e organização das equipes.

Essa dependência entre promessa arquitetural e condições práticas é central para a presente pesquisa. Microsserviços não produzem autonomia apenas por estarem distribuídos em múltiplos repositórios ou processos. A autonomia depende de fronteiras coerentes, contratos bem definidos, baixa dependência de dados compartilhados, infraestrutura de implantação adequada e capacidade da equipe de operar um sistema distribuído. Quando esses elementos não estão presentes, a arquitetura pode preservar os custos da distribuição sem entregar plenamente os benefícios esperados.

Outro aspecto importante é que a literatura sobre microsserviços costuma tratar a decomposição como uma resposta a problemas de monólitos. Faustino et al. (2022), por exemplo, analisam uma migração gradual de monólito para microsserviços, utilizando o monólito modular como etapa intermediária. Esse tipo de estudo é relevante porque mostra que a modularização pode ser usada para controlar o esforço de migração. Entretanto, ele também evidencia que a maior parte da literatura ainda se concentra no caminho monólito para microsserviços, e não no caminho inverso.

### 2.2 Limitações dos Microsserviços

Apesar dos benefícios esperados, a literatura recente registra diversos problemas associados à adoção e operação de microsserviços. Waseem et al. (2023), com base em análise de issues, entrevistas e survey com profissionais, identificam dificuldades recorrentes em integração e entrega contínuas, comunicação entre serviços, configuração, tratamento de exceções, testes, segurança e monitoramento. Esses problemas indicam que a distribuição do sistema amplia o número de pontos de coordenação técnica e operacional.

Waseem et al. (2021) também analisam issues em sistemas open source baseados em microsserviços e mostram que muitos problemas não se limitam ao código de negócio. Parte relevante das dificuldades está associada a build, implantação, infraestrutura, comunicação entre serviços e manutenção de dependências. Isso reforça que a arquitetura de microsserviços desloca parte da complexidade para dimensões operacionais, exigindo maior maturidade em DevOps, automação, observabilidade e governança técnica.

A observabilidade é uma limitação recorrente em sistemas distribuídos. Soldani e Brogi (2021) discutem detecção de anomalias e análise de causa raiz em aplicações baseadas em serviços, mostrando que a identificação da origem de falhas se torna mais complexa quando uma transação atravessa múltiplos componentes. Em um sistema com vários serviços, uma falha percebida pelo usuário pode resultar de comunicação remota, indisponibilidade parcial, inconsistência de dados, erro de configuração, latência ou combinação de eventos. Portanto, o diagnóstico exige correlação de logs, rastreamento distribuído e conhecimento das dependências entre serviços.

A dívida técnica também aparece como efeito relevante. Borowa, Ratkowski e Verdecchia (2025), em estudo de caso industrial sobre uma arquitetura de microsserviços em larga escala, discutem como comunicação inadequada, desalinhamento entre arquitetura e organização, decisões acumuladas e dificuldades de coordenação podem intensificar dívida técnica. Esse achado é especialmente importante para contextos corporativos, nos quais múltiplas equipes, sistemas legados e restrições organizacionais influenciam a evolução arquitetural.

Sorgalla et al. (2021) acrescentam que práticas DevOps e documentação arquitetural são elementos importantes para lidar com a complexidade de sistemas baseados em microsserviços. Quando a documentação, a automação e os processos de entrega não acompanham a distribuição do sistema, a equipe pode enfrentar maior esforço para compreender dependências, executar builds, implantar serviços e coordenar mudanças. Assim, a complexidade dos microsserviços não é apenas técnica; ela também envolve práticas de trabalho, comunicação e organização.

### 2.3 Banco de Dados Compartilhado

O gerenciamento de dados é uma dimensão crítica em arquiteturas de microsserviços. Uma recomendação recorrente na literatura é que cada serviço possua autonomia sobre seus dados, evitando dependência direta de um banco compartilhado. Essa orientação busca preservar baixo acoplamento, permitir evolução independente do modelo de dados e reduzir impactos cruzados entre serviços.

André et al. (2025), ao analisar o uso de bancos de dados em projetos de microsserviços, destacam que o paradigma normalmente se estende à persistência. Em outras palavras, a decomposição em serviços tende a exigir decisões específicas sobre bancos, tecnologias de persistência e formas de integração. O uso de bancos dedicados, múltiplas tecnologias e estratégias de consistência faz parte do esforço de preservar autonomia entre serviços.

No entanto, a prática corporativa pode se afastar desse ideal. Sistemas legados, integrações históricas, restrições de prazo, governança de dados, equipes reduzidas e dependências de negócio podem levar vários serviços a acessar uma mesma base de dados. Nesse cenário, o banco compartilhado reduz a autonomia dos serviços, pois mudanças no modelo de dados podem exigir coordenação entre componentes, sincronização de releases, validação cruzada e cuidado adicional para evitar regressões.

Essa tensão é relevante para a pesquisa porque o caso estudado envolve microsserviços com banco de dados compartilhado. A existência de múltiplos serviços não garante, por si só, independência arquitetural se a persistência permanece acoplada. Quando diferentes serviços dependem das mesmas tabelas, procedures, views ou convenções de dados, a arquitetura pode acumular simultaneamente os custos de um sistema distribuído e as limitações de um modelo de dados compartilhado.

Por esse motivo, o banco de dados compartilhado será tratado como um fator de acoplamento técnico e organizacional. Na etapa empírica, esse fator poderá ser observado por meio de documentos arquiteturais, relatos da equipe e evidências de mudanças que exigem coordenação entre serviços ou módulos. A literatura sustenta principalmente o princípio de autonomia de dados; a presença de banco compartilhado no caso estudado aparece, portanto, como uma tensão entre recomendação arquitetural e realidade corporativa.

### 2.4 Monólito Modular

O monólito modular surge como alternativa intermediária entre o monólito tradicional e os microsserviços. Diferentemente de um monólito sem fronteiras internas claras, o monólito modular organiza a aplicação em módulos com responsabilidades explícitas, regras de dependência e separação lógica entre domínios. Ao mesmo tempo, mantém uma unidade principal de implantação e execução, reduzindo parte da complexidade operacional associada a sistemas distribuídos.

Su e Li (2024) descrevem o monólito modular como uma arquitetura que combina características de monólitos e microsserviços. A proposta preserva a modularidade interna, mas evita parte dos custos de comunicação remota, implantação múltipla e coordenação distribuída. Essa combinação pode ser adequada quando a organização deseja clareza de fronteiras e separação de responsabilidades, mas não possui necessidade, escala ou maturidade operacional suficientes para justificar a distribuição completa em microsserviços.

Faustino et al. (2022) analisam o monólito modular como etapa intermediária em uma migração gradual para microsserviços. Embora o estudo trate do caminho monólito para microsserviços, ele é útil para esta pesquisa porque evidencia que a modularização interna pode ser uma estratégia para controlar complexidade e esforço de migração. A existência de módulos bem definidos permite raciocinar sobre responsabilidades, dependências e evolução do sistema antes de decidir se a distribuição física é necessária.

A principal condição para que o monólito modular seja uma alternativa válida é a preservação das fronteiras internas. Se a aplicação for consolidada em uma única unidade sem disciplina de dependências, a arquitetura pode se transformar em um monólito fortemente acoplado. Assim, o monólito modular exige mecanismos técnicos e organizacionais para manter a separação entre módulos, como convenções de pacotes, testes de arquitetura, APIs internas, documentação de bounded contexts e revisão das dependências.

No contexto desta pesquisa, o monólito modular será analisado não como solução universal, mas como resposta possível a um caso em que os microsserviços não alcançam autonomia plena por causa do banco compartilhado e de dependências operacionais. A hipótese de trabalho não afirma que a consolidação reduz automaticamente incidentes ou custos em produção. O ponto central é avaliar se a equipe percebe maior clareza, menor esforço de coordenação e melhor organização das práticas de desenvolvimento durante a reestruturação.

### 2.5 Trade-offs Arquiteturais

Decisões arquiteturais envolvem trade-offs entre atributos de qualidade. Uma arquitetura pode favorecer escalabilidade e independência de implantação, mas aumentar complexidade operacional. Outra pode reduzir custos de coordenação e simplificar deploy, mas exigir disciplina interna para evitar acoplamento. Portanto, a escolha entre microsserviços e monólito modular deve ser tratada como decisão situada, dependente de contexto técnico, organizacional e econômico.

Waseem et al. (2021), ao propor um modelo de decisão para decomposição em microsserviços, mostram que a escolha de padrões e estratégias de decomposição deve considerar restrições, atributos de qualidade e características da aplicação. Embora o foco do modelo seja a decomposição para microsserviços, sua lógica é útil para pensar o movimento inverso: se os critérios que justificam microsserviços não estão presentes, a manutenção da distribuição pode perder força.

Vale et al. (2022) reforçam essa perspectiva ao analisar como profissionais percebem trade-offs de padrões de microsserviços. Os resultados indicam que padrões arquiteturais não produzem apenas benefícios; eles também introduzem custos, dependências e efeitos colaterais sobre atributos de qualidade. Esse tipo de evidência sustenta a necessidade de confrontar decisões arquiteturais com dados observáveis e percepção dos profissionais, em vez de assumir que um estilo arquitetural é superior em todos os contextos.

A dimensão econômica também participa desses trade-offs. Zambianco et al. (2024) discutem minimização de custo em sistemas multi-cloud com microsserviços, considerando alocação de recursos, qualidade de serviço e reorquestração. Embora esse trabalho trate de otimização de infraestrutura, ele contribui para mostrar que a distribuição em microsserviços possui implicações econômicas ligadas a recursos computacionais, operação e implantação. No caso desta pesquisa, custos financeiros serão usados apenas de forma agregada e quando houver autorização, evitando comparar ambientes não equivalentes como se fossem condições idênticas de produção.

Para a análise empírica, os trade-offs serão observados por meio de três tipos de evidência. A primeira será documental, incluindo decisões arquiteturais, registros de backlog e organização dos repositórios. A segunda será quantitativa-descritiva, com métricas de processo como pull requests, pipelines, falhas de build, lead time e distribuição de trabalho por período. A terceira será perceptiva, obtida por survey e, se viável, entrevista com liderança. A integração dessas fontes permitirá classificar evidências como convergentes, divergentes ou insuficientes.

### 2.6 Síntese e Lacuna de Pesquisa

A literatura revisada sustenta que microsserviços podem oferecer benefícios relevantes quando há necessidade de escalabilidade independente, autonomia de implantação e organização por domínios. Entretanto, os estudos também indicam que essa arquitetura aumenta a complexidade operacional, exige maturidade em DevOps, amplia demandas de observabilidade e pode intensificar dívida técnica quando há desalinhamento entre arquitetura, equipe e processos.

O banco de dados compartilhado aparece como ponto crítico. A literatura recente tende a enfatizar autonomia de dados e persistência independente por serviço, enquanto o caso estudado apresenta a situação oposta: microsserviços que compartilham uma mesma base. Isso permite investigar uma tensão prática entre princípios de microsserviços e restrições corporativas reais.

O monólito modular é apresentado como alternativa capaz de preservar modularidade interna e reduzir parte da complexidade de distribuição, desde que as fronteiras modulares sejam mantidas por disciplina técnica e organizacional. Ainda assim, a literatura disponível concentra-se mais em migrações de monólitos para microsserviços do que em reestruturações de microsserviços para monólito modular.

Dessa forma, a lacuna que orienta esta pesquisa está na análise empírica de um processo de reestruturação arquitetural em ambiente corporativo real, envolvendo microsserviços com banco compartilhado, monólito modular, métricas de processo e percepção da equipe. A contribuição esperada não é demonstrar superioridade universal de uma arquitetura, mas compreender quais mudanças nas práticas de desenvolvimento e na experiência dos profissionais são observadas durante essa reestruturação, bem como quais fatores técnicos, operacionais e econômicos ajudam a explicar a decisão no caso estudado.

## Referências citadas neste capítulo

ANDRÉ, Maxime et al. *An empirical study on database usage in microservices*. arXiv, 2025. Disponível em: <https://arxiv.org/abs/2510.20582>. Acesso em: 18 jun. 2026.

BOROWA, Klara; RATKOWSKI, Andrzej; VERDECCHIA, Roberto. *The technical debt gamble: a case study on technical debt in a large-scale industrial microservice architecture*. arXiv, 2025. Disponível em: <https://arxiv.org/abs/2506.16214>. Acesso em: 18 jun. 2026.

FAUSTINO, Diogo et al. *Stepwise migration of a monolith to a microservices architecture: performance and migration effort evaluation*. arXiv, 2022. Disponível em: <https://arxiv.org/abs/2201.07226>. Acesso em: 18 jun. 2026.

SOLDANI, Jacopo; BROGI, Antonio. *Anomaly detection and failure root cause analysis in (micro)service-based cloud applications: a survey*. arXiv, 2021. Disponível em: <https://arxiv.org/abs/2105.12378>. Acesso em: 18 jun. 2026.

SORGALLA, Jonas et al. *Applying model-driven engineering to stimulate the adoption of DevOps processes in small and medium-sized development organizations*. arXiv, 2021. Disponível em: <https://arxiv.org/abs/2107.12425>. Acesso em: 18 jun. 2026.

SU, Ruoyu; LI, Xiaozhou. *Modular monolith: is this the trend in software architecture?* arXiv, 2024. Disponível em: <https://arxiv.org/abs/2401.11867>. Acesso em: 18 jun. 2026.

VALE, Guilherme et al. *Designing microservice systems using patterns: an empirical study on quality trade-offs*. arXiv, 2022. Disponível em: <https://arxiv.org/abs/2201.03598>. Acesso em: 18 jun. 2026.

WASEEM, Muhammad et al. *On the nature of issues in five open source microservices systems: an empirical study*. arXiv, 2021. Disponível em: <https://arxiv.org/abs/2104.12192>. Acesso em: 18 jun. 2026.

WASEEM, Muhammad et al. *A decision model for selecting patterns and strategies to decompose applications into microservices*. arXiv, 2021. Disponível em: <https://arxiv.org/abs/2110.03889>. Acesso em: 18 jun. 2026.

WASEEM, Muhammad et al. *Understanding the issues, their causes and solutions in microservices systems: an empirical study*. arXiv, 2023. Disponível em: <https://arxiv.org/abs/2302.01894>. Acesso em: 18 jun. 2026.

ZAMBIANCO, Marco; CRETTI, Silvio; SIRACUSA, Domenico. *Cost minimization in multi-cloud systems with runtime microservice re-orchestration*. arXiv, 2024. Disponível em: <https://arxiv.org/abs/2401.01408>. Acesso em: 18 jun. 2026.
