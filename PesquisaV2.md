# Mudanças nas práticas de desenvolvimento e na percepção da equipe durante a reestruturação de microsserviços para monólito modular em um sistema corporativo

## 1 Introdução

A arquitetura de software influencia a forma como sistemas são desenvolvidos, implantados e mantidos ao longo do tempo. Nos últimos anos, a adoção de arquiteturas de microsserviços tem se intensificado no contexto de sistemas corporativos, impulsionada pela busca por escalabilidade, flexibilidade tecnológica e autonomia das equipes. Essa abordagem propõe a divisão da aplicação em serviços menores, com responsabilidades delimitadas e possibilidade de evolução e implantação independentes.

Os benefícios esperados dos microsserviços dependem, porém, de condições técnicas e organizacionais que sustentem a independência entre os serviços. Quando essas condições não estão presentes, a distribuição do sistema pode introduzir novos pontos de comunicação, coordenação e falha. Assim, uma arquitetura criada para favorecer autonomia pode, em determinados contextos, aumentar o esforço necessário para compreender dependências, diagnosticar problemas, coordenar alterações e manter a consistência da solução.

Estudos empíricos mostram que a adoção de microsserviços também está associada a dificuldades relacionadas à integração e entrega contínuas, comunicação entre serviços, configuração, tratamento de exceções e dívida técnica. Ao analisar dados de sistemas de código aberto, entrevistas e respostas de profissionais, Waseem et al. (2023) identificaram problemas recorrentes que atravessam tanto a implementação quanto a operação desse estilo arquitetural. Em um estudo de caso industrial, Borowa, Ratkowski e Verdecchia (2025) observaram ainda que comunicação inadequada e desalinhamento entre a arquitetura do sistema e a estrutura organizacional podem contribuir para o acúmulo de dívida técnica. Esses resultados indicam que a decisão arquitetural não deve se apoiar apenas nos benefícios esperados da distribuição, mas também nas características concretas do sistema, da infraestrutura e das equipes responsáveis por sua manutenção.

O gerenciamento de dados constitui uma dimensão especialmente relevante. Em uma arquitetura de microsserviços, espera-se que os serviços apresentem baixo acoplamento e autonomia sobre seus dados, de forma que alterações em um domínio possam ocorrer com interferência limitada nos demais. André et al. (2025) destacam que o paradigma normalmente se estende à persistência, com bancos dedicados aos serviços e mecanismos que permitam evolução independente. Em contextos corporativos, contudo, restrições legadas, decisões históricas e requisitos de integração podem levar diferentes microsserviços a compartilhar o mesmo banco de dados. Nesse cenário, parte da autonomia esperada é reduzida, enquanto permanecem os custos operacionais de uma aplicação distribuída, como múltiplos processos de implantação, monitoramento, comunicação remota e diagnóstico de falhas.

Uma alternativa a ser considerada nesse contexto é o monólito modular. Diferentemente de um monólito tradicional, no qual as funcionalidades podem apresentar forte acoplamento interno, o monólito modular organiza a aplicação em módulos com fronteiras e responsabilidades explícitas, embora esses módulos sejam executados e implantados como uma única unidade. Su e Li (2024) descrevem essa arquitetura como uma combinação de características associadas aos monólitos e aos microsserviços. Sua viabilidade, porém, depende da preservação efetiva das fronteiras modulares; reunir componentes em uma única unidade de implantação, sem controlar suas dependências, apenas transfere o acoplamento para o interior da aplicação.

A literatura disponível discute amplamente a decomposição de monólitos em microsserviços. Faustino et al. (2022), por exemplo, analisam uma migração gradual na qual o monólito modular funciona como etapa intermediária para a criação de microsserviços. O movimento inverso, de uma arquitetura distribuída para um monólito modular, apresenta cobertura mais limitada, principalmente quando se consideram simultaneamente banco de dados compartilhado, esforço de manutenção, coordenação entre profissionais, práticas de desenvolvimento e percepção da equipe envolvida. Essa lacuna reduz a disponibilidade de evidências que auxiliem organizações a avaliar quando a distribuição deixou de produzir autonomia suficiente para compensar sua complexidade.

Este trabalho parte de um caso corporativo no qual serviços compartilham uma base de dados e a arquitetura passa por um processo de reestruturação para monólito modular. O caso permite examinar mudanças observadas nas práticas de desenvolvimento e na percepção da equipe a partir de evidências do ambiente real, incluindo registros históricos de trabalho, pull requests, pipelines, documentos arquiteturais, dados agregados e respostas dos profissionais envolvidos. A organização, os sistemas e os participantes serão anonimizados, e não serão expostos código-fonte, dados pessoais, valores financeiros sensíveis nem detalhes estratégicos de infraestrutura.

Este estudo contribui ao analisar empiricamente uma decisão arquitetural em ambiente corporativo real, considerando fatores técnicos, operacionais, econômicos e humanos que atravessam a reestruturação de microsserviços com banco de dados compartilhado para uma arquitetura modular.

### 1.1 Problema de pesquisa

Diante desse contexto, estabelece-se a seguinte pergunta de pesquisa:

> Quais mudanças nas práticas de desenvolvimento e na percepção da equipe são observadas durante a reestruturação de microsserviços para monólito modular em um sistema corporativo com banco de dados compartilhado?

A pergunta delimita a análise a uma decisão arquitetural situada. Portanto, o estudo não pretende demonstrar que uma arquitetura é universalmente superior à outra, nem afirmar causalmente que a nova solução já produziu ganhos definitivos em produção. Pretende-se identificar mudanças observáveis no processo de desenvolvimento e na experiência relatada pelos profissionais, considerando os benefícios, custos, restrições e riscos presentes no caso investigado.

Como questão secundária, a pesquisa também buscará compreender quais fatores técnicos, operacionais e econômicos influenciaram a decisão de reestruturar a arquitetura de microsserviços para monólito modular. Essa questão será tratada por meio de análise documental e entrevista semiestruturada com liderança técnica ou gerencial.

### 1.2 Objetivos

#### 1.2.1 Objetivo geral

Analisar mudanças nas práticas de desenvolvimento e na percepção da equipe durante a reestruturação de microsserviços para monólito modular em um sistema corporativo com banco de dados compartilhado.

#### 1.2.2 Objetivos específicos

- caracterizar a arquitetura e o contexto organizacional do sistema estudado, com ênfase nas dependências entre serviços e no compartilhamento do banco de dados;
- identificar, na literatura, benefícios, limitações e critérios de decisão relacionados a microsserviços e monólitos modulares;
- levantar indicadores de processo de desenvolvimento, como volume de alterações, pull requests, pipelines, falhas de build, tempo de aprovação e organização dos repositórios;
- identificar a percepção dos profissionais sobre complexidade, acoplamento, coordenação, clareza modular e esforço de manutenção;
- comparar evidências documentais e métricas de processo da arquitetura anterior e da nova arquitetura, respeitando as diferenças entre produção, transição e homologação;
- compreender, a partir de documentos arquiteturais e entrevista com liderança, os fatores técnicos, operacionais e econômicos que influenciaram a decisão de reestruturação;
- elaborar uma matriz de triangulação que relacione métricas, percepção da equipe, documentos internos e literatura.

### 1.3 Justificativa

No âmbito acadêmico, a pesquisa aborda uma lacuna relacionada à reestruturação de microsserviços para monólito modular. Grande parte dos estudos encontrados concentra-se no movimento de decomposição de monólitos, nos padrões de microsserviços ou nos problemas decorrentes de sua operação. Há menos evidências sobre situações em que uma organização decide reduzir a distribuição do sistema sem abandonar a modularidade interna, sobretudo quando os serviços já compartilham dados e não alcançam autonomia operacional plena. O estudo de um caso real pode acrescentar evidências sobre esse movimento e relacioná-lo a dimensões que, isoladamente, já aparecem na literatura, como dívida técnica, coordenação, observabilidade, manutenção, métricas de processo e percepção de profissionais.

Do ponto de vista prático, decisões de arquitetura afetam o trabalho das equipes e geram consequências de longo prazo. Manter serviços distribuídos implica custos de implantação, monitoramento, comunicação e diagnóstico; consolidá-los, por sua vez, pode criar riscos de acoplamento, perda de isolamento e crescimento desordenado da aplicação. Uma análise baseada em registros do processo de desenvolvimento, documentos arquiteturais, dados agregados e percepção dos profissionais pode tornar essa decisão mais transparente do que uma escolha orientada apenas por preferência técnica ou tendência de mercado. A matriz resultante poderá registrar os critérios considerados, as evidências disponíveis e os limites de sua aplicação.

A relevância social manifesta-se de forma indireta. Sistemas corporativos sustentam processos utilizados por trabalhadores, clientes e outros públicos. Mudanças que reduzam falhas, retrabalho e desperdício de recursos podem contribuir para serviços mais estáveis e para o uso mais responsável da infraestrutura computacional. Essa contribuição não será presumida: deverá ser avaliada a partir dos resultados obtidos, respeitando a confidencialidade da organização e dos participantes.

### 1.4 Hipótese de trabalho

Adota-se como hipótese de trabalho que, em sistemas corporativos nos quais microsserviços compartilham o mesmo banco de dados e não apresentam autonomia operacional plena, a reestruturação para monólito modular tende a ser percebida pela equipe como uma alternativa capaz de reduzir complexidade de coordenação, acoplamento operacional e esforço de manutenção, sem eliminar a modularidade interna do sistema.

Essa hipótese será confrontada com métricas de processo, documentos do projeto, registros de decisão arquitetural e percepções dos profissionais. Sua confirmação dependerá da existência de evidências convergentes entre essas fontes. Também se admite que os dados a refutem ou revelem condições nas quais os ganhos esperados não compensam os riscos da consolidação arquitetural. Como a nova arquitetura ainda não possui período produtivo equivalente ao legado, eventuais evidências econômicas ou operacionais deverão ser interpretadas como indícios ou expectativas, e não como comprovação definitiva de redução de custo ou incidentes em produção.

## Referências citadas nesta versão

ANDRÉ, Maxime et al. *An empirical study on database usage in microservices*. arXiv, 2025. Disponível em: <https://arxiv.org/abs/2510.20582>. Acesso em: 18 jun. 2026.

BOROWA, Klara; RATKOWSKI, Andrzej; VERDECCHIA, Roberto. *The technical debt gamble: a case study on technical debt in a large-scale industrial microservice architecture*. arXiv, 2025. Disponível em: <https://arxiv.org/abs/2506.16214>. Acesso em: 18 jun. 2026.

FAUSTINO, Diogo et al. *Stepwise migration of a monolith to a microservices architecture: performance and migration effort evaluation*. arXiv, 2022. Disponível em: <https://arxiv.org/abs/2201.07226>. Acesso em: 18 jun. 2026.

SU, Ruoyu; LI, Xiaozhou. *Modular monolith: is this the trend in software architecture?* arXiv, 2024. Disponível em: <https://arxiv.org/abs/2401.11867>. Acesso em: 18 jun. 2026.

WASEEM, Muhammad et al. *Understanding the issues, their causes and solutions in microservices systems: an empirical study*. arXiv, 2023. Disponível em: <https://arxiv.org/abs/2302.01894>. Acesso em: 18 jun. 2026.
