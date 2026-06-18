# Fatores técnicos, operacionais e econômicos na reestruturação de microsserviços para monólito modular em um sistema corporativo

## 1 Introdução

A arquitetura de software influencia a forma como sistemas são desenvolvidos, implantados e mantidos ao longo do tempo. Entre as abordagens adotadas em sistemas corporativos, a arquitetura de microsserviços ganhou espaço por propor a divisão da aplicação em serviços menores, com responsabilidades delimitadas e possibilidade de evolução e implantação independentes. Essa organização pode favorecer escalabilidade, flexibilidade tecnológica e autonomia das equipes. Entretanto, tais benefícios dependem de condições técnicas e organizacionais que sustentem a independência entre os serviços. Quando essas condições não estão presentes, a distribuição do sistema pode introduzir novos pontos de comunicação, coordenação e falha.

Estudos empíricos mostram que a adoção de microsserviços também está associada a dificuldades relacionadas à integração e entrega contínuas, comunicação entre serviços, configuração, tratamento de exceções e dívida técnica. Ao analisar dados de sistemas de código aberto, entrevistas e respostas de profissionais, Waseem et al. (2023) identificaram problemas recorrentes que atravessam tanto a implementação quanto a operação desse estilo arquitetural. Em um estudo de caso industrial, Borowa, Ratkowski e Verdecchia (2025) observaram ainda que comunicação inadequada e desalinhamento entre a arquitetura do sistema e a estrutura organizacional podem contribuir para o acúmulo de dívida técnica. Esses resultados indicam que a decisão arquitetural não deve se apoiar apenas nos benefícios esperados da distribuição, mas também nas características concretas do sistema, da infraestrutura e das equipes responsáveis por sua manutenção.

O gerenciamento de dados constitui uma dimensão especialmente relevante. Em uma arquitetura de microsserviços, espera-se que os serviços apresentem baixo acoplamento e autonomia sobre seus dados, de forma que alterações em um domínio possam ocorrer com interferência limitada nos demais. André et al. (2025) destacam que o paradigma normalmente se estende à persistência, com bancos dedicados aos serviços e mecanismos que permitam evolução independente. Em contextos corporativos, contudo, restrições legadas, decisões históricas e requisitos de integração podem levar diferentes microsserviços a compartilhar o mesmo banco de dados. Nesse cenário, parte da autonomia esperada é reduzida, enquanto permanecem os custos operacionais de uma aplicação distribuída, como múltiplos processos de implantação, monitoramento, comunicação remota e diagnóstico de falhas.

Uma alternativa a ser considerada nesse contexto é o monólito modular. Diferentemente de um monólito tradicional, no qual as funcionalidades podem apresentar forte acoplamento interno, o monólito modular organiza a aplicação em módulos com fronteiras e responsabilidades explícitas, embora esses módulos sejam executados e implantados como uma única unidade. Su e Li (2024) descrevem essa arquitetura como uma combinação de características associadas aos monólitos e aos microsserviços. Sua viabilidade, porém, depende da preservação efetiva das fronteiras modulares; reunir componentes em uma única unidade de implantação, sem controlar suas dependências, apenas transfere o acoplamento para o interior da aplicação.

A literatura disponível discute amplamente a decomposição de monólitos em microsserviços. Faustino et al. (2022), por exemplo, analisam uma migração gradual na qual o monólito modular funciona como etapa intermediária para a criação de microsserviços. O movimento inverso, de uma arquitetura distribuída para um monólito modular, apresenta cobertura mais limitada, principalmente quando se consideram simultaneamente banco de dados compartilhado, esforço de manutenção, coordenação entre profissionais e custos de infraestrutura. Essa lacuna reduz a disponibilidade de evidências que auxiliem organizações a avaliar quando a distribuição deixou de produzir autonomia suficiente para compensar sua complexidade.

Este trabalho parte de um caso corporativo no qual serviços compartilham uma base de dados e a arquitetura passa por um processo de reestruturação. O caso permite examinar a decisão com base em evidências do ambiente real, incluindo registros históricos de trabalho, bugs, incidentes, esforço, manutenção e custos agregados de nuvem, além da percepção dos profissionais envolvidos. A organização, os sistemas e os participantes serão anonimizados, e não serão expostos código-fonte, dados pessoais, valores financeiros sensíveis nem detalhes estratégicos de infraestrutura.

### 1.1 Problema de pesquisa

Diante desse contexto, estabelece-se a seguinte pergunta de pesquisa:

> Como fatores técnicos, operacionais e econômicos influenciam a reestruturação arquitetural de microsserviços para monólito modular em um sistema corporativo com banco de dados compartilhado?

A pergunta delimita a análise a uma decisão arquitetural situada. Portanto, o estudo não pretende demonstrar que uma arquitetura é universalmente superior à outra. Pretende-se identificar os fatores que ajudam a explicar a decisão no caso investigado, considerando os benefícios, custos, restrições e riscos observados.

### 1.2 Objetivos

#### 1.2.1 Objetivo geral

Analisar como fatores técnicos, operacionais e econômicos influenciam a reestruturação de uma arquitetura de microsserviços para um monólito modular em um sistema corporativo com banco de dados compartilhado.

#### 1.2.2 Objetivos específicos

- caracterizar a arquitetura e o contexto organizacional do sistema estudado, com ênfase nas dependências entre serviços e no compartilhamento do banco de dados;
- identificar, na literatura, benefícios, limitações e critérios de decisão relacionados a microsserviços e monólitos modulares;
- levantar indicadores de fluxo, qualidade, esforço, manutenção e custo a partir de dados corporativos agregados e anonimizados;
- examinar a percepção dos profissionais envolvidos acerca da complexidade técnica, operacional e econômica das arquiteturas analisadas;
- confrontar as evidências documentais e quantitativas com as percepções da equipe;
- elaborar uma matriz de fatores que possa apoiar a análise da decisão arquitetural no caso estudado.

### 1.3 Justificativa

No âmbito acadêmico, a pesquisa aborda uma lacuna relacionada à reestruturação de microsserviços para monólito modular. Grande parte dos estudos encontrados concentra-se no movimento de decomposição de monólitos, nos padrões de microsserviços ou nos problemas decorrentes de sua operação. Há menos evidências sobre situações em que uma organização decide reduzir a distribuição do sistema sem abandonar a modularidade interna, sobretudo quando os serviços já compartilham dados e não alcançam autonomia operacional plena. O estudo de um caso real pode acrescentar evidências sobre esse movimento e relacioná-lo a dimensões que, isoladamente, já aparecem na literatura, como dívida técnica, coordenação, observabilidade, manutenção e custo.

Do ponto de vista prático, decisões de arquitetura afetam o trabalho das equipes e geram consequências de longo prazo. Manter serviços distribuídos implica custos de implantação, monitoramento, comunicação e diagnóstico; consolidá-los, por sua vez, pode criar riscos de acoplamento, perda de isolamento e crescimento desordenado da aplicação. Uma análise baseada em registros do processo de desenvolvimento, dados agregados de infraestrutura e percepção dos profissionais pode tornar essa decisão mais transparente do que uma escolha orientada apenas por preferência técnica ou tendência de mercado. A matriz resultante poderá registrar os critérios considerados, as evidências disponíveis e os limites de sua aplicação.

A relevância social manifesta-se de forma indireta. Sistemas corporativos sustentam processos utilizados por trabalhadores, clientes e outros públicos. Mudanças que reduzam falhas, retrabalho e desperdício de recursos podem contribuir para serviços mais estáveis e para o uso mais responsável da infraestrutura computacional. Essa contribuição não será presumida: deverá ser avaliada a partir dos resultados obtidos, respeitando a confidencialidade da organização e dos participantes.

### 1.4 Hipótese de trabalho

Adota-se como hipótese de trabalho que, em sistemas corporativos nos quais microsserviços compartilham o mesmo banco de dados e não apresentam autonomia operacional plena, a adoção de um monólito modular pode reduzir a complexidade operacional, os custos de manutenção e o esforço de coordenação, sem eliminar a modularidade interna do sistema.

Essa hipótese será confrontada com métricas operacionais e econômicas, documentos do projeto e percepções dos profissionais. Sua confirmação dependerá da existência de evidências convergentes entre essas fontes. Também se admite que os dados a refutem ou revelem condições nas quais os ganhos esperados não compensam os riscos da consolidação arquitetural.

## Referências citadas nesta versão

ANDRÉ, Maxime et al. *An empirical study on database usage in microservices*. arXiv, 2025. Disponível em: <https://arxiv.org/abs/2510.20582>. Acesso em: 18 jun. 2026.

BOROWA, Klara; RATKOWSKI, Andrzej; VERDECCHIA, Roberto. *The technical debt gamble: a case study on technical debt in a large-scale industrial microservice architecture*. arXiv, 2025. Disponível em: <https://arxiv.org/abs/2506.16214>. Acesso em: 18 jun. 2026.

FAUSTINO, Diogo et al. *Stepwise migration of a monolith to a microservices architecture: performance and migration effort evaluation*. arXiv, 2022. Disponível em: <https://arxiv.org/abs/2201.07226>. Acesso em: 18 jun. 2026.

SU, Ruoyu; LI, Xiaozhou. *Modular monolith: is this the trend in software architecture?* arXiv, 2024. Disponível em: <https://arxiv.org/abs/2401.11867>. Acesso em: 18 jun. 2026.

WASEEM, Muhammad et al. *Understanding the issues, their causes and solutions in microservices systems: an empirical study*. arXiv, 2023. Disponível em: <https://arxiv.org/abs/2302.01894>. Acesso em: 18 jun. 2026.
