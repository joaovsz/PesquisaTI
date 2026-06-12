# Matriz de Literatura - Monolito Modular x Microsserviços

Data de compilação: 2026-06-12

Total de fontes no corpus atual: 11

Recorte temporal: 2021-2026

## Legenda

- `S`: sustenta o tema
- `P`: sustenta parcialmente
- `C`: apresenta contraponto, limitação ou tensão
- `-`: não aborda diretamente

## Temas

| Código | Tema |
|---|---|
| T1 | Benefícios esperados de microsserviços |
| T2 | Complexidade operacional |
| T3 | Dívida técnica e manutenção |
| T4 | Monólito modular como alternativa arquitetural |
| T5 | Migração e esforço de reestruturação |
| T6 | Observabilidade, falhas e causa raiz |
| T7 | DevOps, equipe e organização |
| T8 | Custos e fatores econômicos |
| T9 | Banco de dados compartilhado/autonomia de dados |
| T10 | Lacuna sobre migração reversa |
| T11 | Decisões arquiteturais e trade-offs |

## Matriz Básica

| ID | Fonte | Ano | Método/tipo | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 |
|---|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| LIT-001 | Faustino et al. | 2022 | Avaliação experimental/estudo aplicado | S | P | P | S | S | - | - | P | - | P | P |
| LIT-002 | Su e Li | 2024 | Revisão de literatura cinzenta | P | P | - | S | P | - | - | - | - | S | P |
| LIT-004 | Waseem et al. | 2023 | Estudo empírico misto | S | S | P | - | - | P | S | P | - | P | P |
| LIT-006 | Borowa et al. | 2025 | Estudo de caso industrial | P | S | S | - | - | P | S | P | - | P | P |
| LIT-007 | Waseem et al. | 2021 | Estudo empírico de issues | P | S | S | - | - | P | P | - | - | P | P |
| LIT-008 | Soldani e Brogi | 2021 | Survey/revisão técnica | P | S | - | - | - | S | P | - | - | - | - |
| LIT-009 | Sorgalla et al. | 2021 | Estudo sobre DevOps/MDE | P | S | P | - | - | P | S | P | - | P | P |
| LIT-011 | André et al. | 2025 | Estudo empírico em projetos GitHub | P | P | P | - | - | - | - | - | S | P | P |
| LIT-012 | Waseem et al. | 2021 | Modelo de decisão arquitetural | S | S | - | - | S | - | P | - | P | P | S |
| LIT-013 | Vale et al. | 2022 | Entrevistas com especialistas | S | S | P | - | P | P | P | P | P | P | S |
| LIT-014 | Zambianco et al. | 2024 | Otimização de custo em multi-cloud | P | S | - | - | - | P | - | S | - | - | P |

## Síntese de Cobertura

| Tema | Cobertura | Interpretação |
|---|---|---|
| T1 Benefícios esperados de microsserviços | Moderada | A literatura reconhece ganhos esperados, mas o corpus atual foca mais nos custos e problemas |
| T2 Complexidade operacional | Forte | Vários estudos tratam problemas, causas, observabilidade e coordenação operacional |
| T3 Dívida técnica e manutenção | Forte | Waseem 2021 e Borowa 2025 dão boa sustentação, com apoio de outros estudos |
| T4 Monólito modular | Moderada | Su 2024 e Faustino 2022 sustentam o conceito; ainda cabe buscar mais fontes |
| T5 Migração e esforço | Moderada | Faustino 2022 é central; faltam estudos sobre sentido microsserviços -> monólito modular |
| T6 Observabilidade/falhas | Forte | Soldani 2021 e Waseem 2023 sustentam bem o eixo operacional |
| T7 DevOps/equipe/organização | Forte | Waseem, Borowa e Sorgalla sustentam impactos organizacionais |
| T8 Custos/economia | Moderada | Zambianco 2024 cobre custo de infraestrutura em cloud; ainda faltam fontes sobre TCO, custo de equipe e manutenção |
| T9 Banco compartilhado | Moderada | André 2025 e Waseem 2021 sustentam autonomia de dados e banco por serviço; banco compartilhado aparece como tensão frente à recomendação de independência |
| T10 Migração reversa | Fraca | A ausência de estudos diretos pode ser parte da lacuna |
| T11 Decisões arquiteturais | Forte | Waseem 2021 e Vale 2022 sustentam modelos de decisão, padrões, atributos de qualidade e trade-offs |

## Fontes Fundamentais

| Prioridade | Fonte | Motivo |
|---:|---|---|
| 1 | Faustino et al. (2022) | Mais próximo do tema de monólito modular e esforço de migração |
| 2 | Su e Li (2024) | Define e contextualiza monólito modular |
| 3 | Waseem et al. (2023) | Evidência empírica forte sobre problemas em microsserviços |
| 4 | Borowa et al. (2025) | Estudo industrial recente sobre dívida técnica em microsserviços |
| 5 | Waseem et al. (2021) | Base empírica sobre issues em sistemas de microsserviços |
| 6 | André et al. (2025) | Evidência empírica recente sobre bancos de dados em microsserviços |
| 7 | Waseem et al. (2021) - decisão | Modelo para discutir decisões arquiteturais e atributos de qualidade |

## Fontes Complementares

| Fonte | Uso recomendado |
|---|---|
| Soldani e Brogi (2021) | Observabilidade, falhas, anomalias e causa raiz |
| Sorgalla et al. (2021) | DevOps, documentação e complexidade organizacional |
| Vale et al. (2022) | Trade-offs de padrões em microsserviços e métricas de atributos de qualidade |
| Zambianco et al. (2024) | Custo de infraestrutura, cloud, alocação de recursos e QoS |

## Tensões e Contradições Iniciais

| Tensão | Fontes | Leitura preliminar |
|---|---|---|
| Microsserviços prometem autonomia, mas geram complexidade operacional | Waseem 2023; Waseem 2021; Borowa 2025 | A arquitetura pode aumentar o custo de coordenação, diagnóstico e manutenção |
| Monólito modular reduz distribuição, mas exige disciplina modular | Su 2024; Faustino 2022 | A alternativa só é defensável se preservar fronteiras internas claras |
| Migração para microsserviços é bem estudada, mas migração reversa é pouco documentada | Faustino 2022; Su 2024 | A lacuna pode justificar o estudo aplicado |
| Custos aparecem como esforço e manutenção, mas pouco como custo financeiro direto | Faustino 2022; Borowa 2025; Waseem 2023 | A pesquisa pode contribuir usando dados agregados do Azure DevOps, se autorizados |
| Microsserviços recomendam autonomia de dados, mas o caso real usa banco compartilhado | André 2025; Laigner 2020; Waseem 2021 decisão | A pesquisa pode explorar a tensão entre princípio arquitetural e restrições legadas/corporativas |
| Decisões por padrões precisam considerar atributos de qualidade conflitantes | Waseem 2021 decisão; Vale 2022 | A decisão entre microsserviços e monolito modular deve ser tratada como trade-off, não como escolha universal |

## Lacunas Para Busca Complementar

1. Estudos recentes sobre TCO, custo de equipe e custo de manutenção de microsserviços.
2. Estudos especificamente sobre banco de dados compartilhado em arquitetura de microsserviços.
3. Estudos sobre migração de microsserviços para monólito modular.
4. Estudos de decisão arquitetural em contexto corporativo com dados internos.

## Uso na Revisão de Literatura

A revisão deve ser escrita por temas, não por artigo:

1. Microsserviços: benefícios esperados e adoção.
2. Complexidade operacional e organizacional de microsserviços.
3. Dívida técnica, manutenção e observabilidade.
4. Monólito modular como alternativa ou etapa arquitetural.
5. Fatores técnicos, operacionais e econômicos de decisão.
6. Lacuna: poucos estudos sobre reestruturação de microsserviços para monólito modular, especialmente em sistemas corporativos com banco compartilhado.
