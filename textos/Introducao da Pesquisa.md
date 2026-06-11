# Introdução da Pesquisa

**Título provisório:** Análise de vulnerabilidades em aplicações web geradas por IA a partir de prompts de usuários inexperientes

**Versão:** 1.0

**Base de escrita:** Plano de ação, feedback do professor, Aula 02 - Do Tema ao Problema, Aula 03 - Pilar da Pesquisa e literaturas extraídas em `extracts/`.

---

## 1. Introdução

A inteligência artificial generativa tem provocado mudanças significativas na forma como sistemas de software são concebidos, implementados e avaliados. Em particular, os Large Language Models (LLMs) ampliaram a capacidade de geração automática de código, permitindo que usuários descrevam funcionalidades em linguagem natural e recebam, como resposta, trechos de código, componentes, páginas ou até aplicações completas. Esse movimento altera a relação tradicional entre usuário, programador e ferramenta, pois desloca parte do processo de desenvolvimento da escrita manual de instruções formais para a formulação de intenções em linguagem natural.

Esse fenômeno também aprofunda uma tendência já observada nas plataformas low-code e no-code: a democratização do desenvolvimento de software. Enquanto ferramentas low-code/no-code reduzem a necessidade de programação por meio de componentes visuais, modelos e automações, os AI app builders avançam um passo adicional ao permitir que a aplicação seja gerada a partir de prompts. Gadde (2025) descreve esse movimento como uma mudança no paradigma de acessibilidade da engenharia de software, na qual a linguagem natural passa a funcionar como ponte entre a intenção do usuário e a criação de software funcional.

Nesse contexto, ganha relevância o conceito de vibe coding, entendido como uma prática em que o usuário descreve o resultado esperado e delega à IA a escrita, organização e adaptação do código. Adam (2026) observa que ferramentas como Vercel v0, bolt.new, Lovable e Replit Agent permitem que pessoas sem formação formal em programação criem aplicações web funcionais a partir de descrições em linguagem natural. Embora esse cenário amplie o acesso à criação de software, ele também modifica a natureza da responsabilidade técnica, pois o usuário passa a operar como formulador de intenção, e não necessariamente como alguém capaz de compreender, revisar ou auditar o código produzido.

O problema central dessa transformação é que uma aplicação funcional não é necessariamente uma aplicação segura. Usuários inexperientes tendem a avaliar o resultado gerado pela IA a partir da interface e do comportamento aparente do sistema, verificando se a aplicação “funciona” conforme solicitado. No entanto, falhas de segurança podem permanecer invisíveis nesse tipo de avaliação, especialmente quando envolvem validação inadequada de entradas, controle de acesso insuficiente, autenticação frágil, exposição de dados sensíveis, configurações inseguras ou uso de dependências vulneráveis.

Essa preocupação é reforçada por estudos recentes sobre código gerado por IA. Li et al. (2025), ao proporem o benchmark SafeGenBench, argumentam que a avaliação de segurança em código gerado por LLMs ainda é insuficientemente explorada quando comparada às avaliações de correção funcional e eficiência. Os autores utilizam SAST e julgamento baseado em LLMs para analisar vulnerabilidades em código gerado, considerando categorias relacionadas ao OWASP Top 10 e à Common Weakness Enumeration (CWE). De forma complementar, Cotroneo, Improta e Liguori (2025) identificam que código gerado por IA pode apresentar perfis específicos de defeitos e vulnerabilidades, incluindo maior presença de vulnerabilidades de alto risco em determinadas condições.

No caso dos AI app builders, a questão torna-se ainda mais sensível porque a geração não se limita a funções isoladas ou pequenos trechos de código. Essas plataformas podem criar aplicações completas, combinando interface, lógica de negócio, persistência de dados, rotas, dependências e configurações. Assim, decisões omitidas no prompt podem ser preenchidas automaticamente pela ferramenta. Quando o usuário não solicita explicitamente autenticação segura, validação de entradas, controle de permissões, proteção de dados ou tratamento adequado de erros, a aplicação gerada pode assumir padrões inseguros ou simplesmente deixar de implementar mecanismos essenciais de proteção.

O fator humano, portanto, ocupa posição central nesta pesquisa. O usuário inexperiente não apenas utiliza a ferramenta, mas orienta a geração da aplicação por meio do prompt. Se esse prompt for vago, incompleto ou focado apenas na funcionalidade aparente, a plataforma pode gerar sistemas que atendem ao objetivo imediato do usuário, mas que apresentam vulnerabilidades classificáveis por referências consolidadas de segurança. Gandhi (2026) discute esse risco no contexto de vibe coding ao destacar a lacuna de compreensão entre o código gerado e a capacidade humana de revisá-lo criticamente, o que pode gerar uma percepção equivocada de competência e segurança.

Para analisar esse problema, referências como o OWASP Top 10 e a CWE são fundamentais. O OWASP Top 10 organiza riscos críticos recorrentes em aplicações web, como falhas de controle de acesso, injeção, configurações inseguras e falhas de autenticação. A CWE, por sua vez, oferece uma taxonomia padronizada de fraquezas de software, permitindo classificar achados de forma mais precisa. Ferramentas de Static Application Security Testing (SAST) contribuem para identificar padrões vulneráveis no código-fonte sem executar a aplicação, mas seus resultados precisam ser complementados por validação manual, pois podem conter falsos positivos, falsos negativos ou não capturar falhas lógicas de negócio.

Apesar da existência de pesquisas sobre geração de código por LLMs, segurança de código gerado por IA e democratização do desenvolvimento, ainda há uma lacuna relevante na análise empírica de aplicações web completas criadas por plataformas AI app builders a partir de prompts formulados por usuários inexperientes. Grande parte dos estudos existentes concentra-se em trechos de código, tarefas controladas de programação ou avaliação de assistentes de código. Ainda são limitadas as investigações que conectam, de forma causal, as características do prompt, a aplicação web gerada e as vulnerabilidades efetivamente detectadas no código.

Diante desse contexto, esta pesquisa busca responder à seguinte pergunta: **como o uso de prompts por usuários inexperientes influencia a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders?**

Parte-se da hipótese de que prompts formulados por usuários inexperientes, especialmente quando vagos, incompletos ou sem requisitos explícitos de segurança, tendem a produzir aplicações web com maior incidência ou severidade de vulnerabilidades classificáveis por OWASP Top 10 e CWE. A relação investigada considera o fluxo entre prompt, interpretação da plataforma, código gerado, detecção automatizada por SAST e validação manual baseada em critérios de segurança.

O objetivo geral desta pesquisa é analisar de que forma prompts formulados por usuários inexperientes influenciam a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders. Para atingir esse objetivo, o estudo tem como objetivos específicos: mapear conceitos e estudos relacionados à geração de código por LLMs, AI app builders, vibe coding e segurança de aplicações web; gerar ou selecionar aplicações web criadas por plataformas AI app builders a partir de prompts que simulem usuários inexperientes; classificar os prompts segundo critérios objetivos de complexidade e presença de requisitos técnicos ou de segurança; identificar vulnerabilidades no código gerado por meio de ferramentas SAST e checklist manual baseado no OWASP Top 10; classificar as vulnerabilidades encontradas segundo categorias OWASP Top 10, CWE e níveis de severidade; e analisar a relação entre características dos prompts e a ocorrência de vulnerabilidades nas aplicações geradas.

A justificativa acadêmica da pesquisa está na contribuição para a literatura sobre segurança em software gerado por IA, deslocando o foco de avaliações baseadas em trechos isolados de código para aplicações web completas geradas por plataformas AI app builders. A justificativa prática está na possibilidade de apoiar desenvolvedores, professores, equipes de segurança e usuários dessas plataformas na compreensão dos riscos associados à criação automatizada de aplicações sem revisão técnica adequada. A justificativa social está relacionada ao fato de que a democratização do desenvolvimento pode ampliar o acesso à criação de soluções digitais, mas também pode facilitar a disseminação de aplicações inseguras, expondo usuários, dados pessoais e pequenos negócios a riscos evitáveis.

---

## 2. Verificação Contra o Padrão das Aulas

| Critério das aulas | Como foi atendido |
|---|---|
| Contextualização do tema | Parágrafos 1 a 3 contextualizam IA generativa, low-code/no-code, AI app builders e vibe coding |
| Problema de pesquisa | Parágrafos 4 a 9 delimitam o problema de segurança em aplicações geradas por IA |
| Pergunta clara e viável | Pergunta explicitada em parágrafo próprio |
| Objetivo geral | Declarado após a hipótese |
| Objetivos específicos | Listados no mesmo parágrafo do objetivo geral, em sequência lógica |
| Justificativa | Último parágrafo apresenta justificativa acadêmica, prática e social |
| Hipótese | Declarada em parágrafo próprio e conectada ao fluxo causal prompt -> código -> vulnerabilidade |
| Lacuna de pesquisa | Parágrafo 9 explicita a lacuna empírica |

---

## 3. Referências Preliminares Usadas Nesta Versão

ADAM, Zachary. *AI-Assisted Development and the Reshaping of Junior Developer Roles: Risks, Opportunities, and Market Implications*. Aethex Web Solutions, 2026.

COTRONEO, Domenico; IMPROTA, Cristina; LIGUORI, Pietro. *Human-Written vs. AI-Generated Code: A Large-Scale Study of Defects, Vulnerabilities, and Complexity*. University of Naples Federico II.

GADDE, Akhilesh. *Democratizing Software Engineering through Generative AI and Vibe Coding: The Evolution of No-Code Development*. Journal of Computer Science and Technology Studies, 2025.

GANDHI, Deep. *Survey On Systemic Security Risks in Vibe Coding and Autonomous Development Workflows*. TechRxiv, 2026.

LI, Xinghang et al. *SafeGenBench: A Benchmark Framework for Security Vulnerability Detection in LLM-Generated Code*. arXiv, 2025.

OWASP FOUNDATION. *OWASP Top 10*. 2021.

MITRE. *Common Weakness Enumeration (CWE)*.
