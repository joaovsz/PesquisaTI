# Protocolo Metodológico Inicial

Última atualização: 2026-06-12

## Tipo de Pesquisa

Esta pesquisa caracteriza-se como um estudo de caso aplicado, de abordagem mista, com objetivo explicativo e descritivo.

A dimensão quantitativa envolve métricas operacionais e econômicas extraídas de ferramentas corporativas, como Azure DevOps e dados agregados de custo de nuvem.

A dimensão qualitativa envolve survey com profissionais de TI e análise interpretativa dos fatores técnicos, operacionais e econômicos percebidos durante a reestruturação arquitetural.

## Objeto de Estudo

O objeto de estudo é um sistema corporativo em processo de reestruturação arquitetural envolvendo microsserviços e monolito modular.

O contexto possui uma característica relevante para a pesquisa: parte dos microsserviços compartilha o mesmo banco de dados, o que pode reduzir a autonomia arquitetural esperada em uma arquitetura de microsserviços e aumentar o custo de coordenação, manutenção e evolução.

## Pergunta de Pesquisa

Como fatores técnicos, operacionais e econômicos influenciam a reestruturação arquitetural de microsserviços para monolito modular em um sistema corporativo com banco de dados compartilhado?

## Hipótese de Trabalho

Em sistemas corporativos nos quais microsserviços compartilham o mesmo banco de dados e não possuem autonomia operacional plena, a adoção de monolito modular pode reduzir complexidade operacional, custos de manutenção e esforço de coordenação sem eliminar a modularidade interna do sistema.

## Fontes de Dados

| Fonte | Tipo | Finalidade |
|---|---|---|
| Azure DevOps | Quantitativa/documental | Levantar métricas de fluxo, qualidade, esforço e manutenção |
| Dados de custo de nuvem | Quantitativa/econômica | Levantar custos agregados relacionados à operação da arquitetura |
| Survey com equipe de TI | Qualitativa/quantitativa | Capturar percepção de profissionais sobre complexidade, manutenção, custos e decisão arquitetural |
| Documentos e diagramas internos | Documental | Entender arquitetura, módulos, serviços e dependências |
| Revisão de literatura | Teórica | Fundamentar microsserviços, monólito modular, trade-offs e decisão arquitetural |

## Métricas Candidatas do Azure DevOps

| Dimensão | Métrica | Possível agregação |
|---|---|---|
| Fluxo | lead time | média/mediana por período |
| Fluxo | cycle time | média/mediana por período |
| Fluxo | quantidade de work items concluídos | por mês, tipo ou módulo |
| Qualidade | quantidade de bugs | por período, módulo ou sistema |
| Qualidade | retrabalho | work items reabertos ou relacionados a correção |
| Qualidade | incidentes/hotfixes | por período ou módulo |
| Esforço | horas estimadas | por tipo de demanda ou módulo |
| Esforço | horas realizadas | por tipo de demanda ou módulo |
| Esforço | variação estimado x realizado | percentual ou diferença agregada |
| Manutenção | tarefas de dívida técnica | por período ou módulo |
| Entrega | pull requests | quantidade e tempo de aprovação, se disponível |
| Entrega | frequência de deploy | por período, pipeline ou módulo |

## Métricas Candidatas de Custo de Nuvem

| Dimensão | Métrica | Observação |
|---|---|---|
| Custo mensal | custo total agregado | usar por período, sem detalhamento sensível |
| Custo por recurso | custo por categoria de serviço | exemplo: compute, storage, database, network |
| Custo por sistema/módulo | custo agregado por agrupamento | somente se houver tagueamento confiável |
| Variação temporal | evolução mensal | comparar antes/durante/depois, se houver períodos definidos |
| Custo relativo | índice ou percentual | alternativa para evitar valores brutos |

## Survey

### Público-alvo

Profissionais envolvidos direta ou indiretamente no sistema analisado:

- desenvolvedores;
- analistas de negócio;
- QA/testes;
- DevOps/infraestrutura;
- liderança técnica;
- arquitetura, se aplicável.

### Dimensões do Survey

| Dimensão | O que medir |
|---|---|
| Complexidade técnica | entendimento do sistema, dependências, acoplamento, banco compartilhado |
| Complexidade operacional | deploy, observabilidade, rastreabilidade de erros, troubleshooting |
| Manutenção | esforço para corrigir bugs, evoluir funcionalidades e evitar regressões |
| Comunicação | coordenação entre perfis, dependências entre equipes, alinhamento de domínio |
| Custos percebidos | percepção de custo de infraestrutura, esforço e retrabalho |
| Monólito modular | percepção sobre benefícios e riscos da reestruturação |

### Formato Sugerido

Escala Likert de 1 a 5, combinada com perguntas abertas curtas.

Exemplo de escala:

| Valor | Significado |
|---:|---|
| 1 | Discordo totalmente |
| 2 | Discordo parcialmente |
| 3 | Neutro |
| 4 | Concordo parcialmente |
| 5 | Concordo totalmente |

## Critérios de Anonimização

| Dado | Tratamento |
|---|---|
| Pessoas | não coletar nome; registrar apenas perfil ou função |
| Sistemas | substituir por identificadores fictícios |
| Times | agrupar por função ou perfil |
| Valores financeiros | usar valores agregados, percentuais, índices ou faixas |
| Work items | não expor títulos ou descrições sensíveis |
| Código e infraestrutura | não publicar |

## Estratégia de Análise

1. Consolidar métricas quantitativas por período e módulo anonimizado.
2. Calcular indicadores descritivos: totais, médias, medianas, variações e percentuais.
3. Consolidar respostas do survey por dimensão.
4. Comparar percepção da equipe com dados operacionais.
5. Organizar achados em três grupos:
   - fatores técnicos;
   - fatores operacionais;
   - fatores econômicos.
6. Construir matriz de decisão arquitetural.

## Matriz de Decisão Arquitetural - Estrutura Inicial

| Fator | Evidência quantitativa | Evidência qualitativa | Interpretação |
|---|---|---|---|
| Banco compartilhado | A preencher | A preencher | A preencher |
| Complexidade de deploy | A preencher | A preencher | A preencher |
| Observabilidade/troubleshooting | A preencher | A preencher | A preencher |
| Manutenção/retrabalho | A preencher | A preencher | A preencher |
| Custo de nuvem | A preencher | A preencher | A preencher |
| Esforço de evolução | A preencher | A preencher | A preencher |
| Clareza modular | A preencher | A preencher | A preencher |

## Riscos Metodológicos

| Risco | Mitigação |
|---|---|
| Viés do pesquisador por atuar no contexto | declarar posicionamento e usar triangulação de dados |
| Dados incompletos do Azure DevOps | registrar limitações e usar apenas métricas confiáveis |
| Baixa adesão ao survey | manter questionário curto e anônimo |
| Identificação indireta da empresa | anonimizar sistemas, pessoas e valores sensíveis |
| Relação causal fraca | tratar o estudo como análise de fatores e não como prova causal absoluta |

## Próximas Tarefas Metodológicas

- [ ] Definir período de análise.
- [ ] Definir quais projetos/repositórios/work item types entram no estudo.
- [ ] Criar questionário do survey.
- [ ] Criar template de extração do Azure DevOps.
- [ ] Criar template de custos de nuvem.
- [ ] Definir como representar valores financeiros: bruto, percentual, índice ou faixa.
- [ ] Definir matriz final de decisão arquitetural.
