# Relatório de Busca Complementar - Literatura

Data: 2026-06-12

Skill aplicada: `academic-research-suite`, fluxo de revisão de literatura, fase de busca e triagem bibliográfica.

## Objetivo da Busca

Complementar o corpus do tema "monolito modular x microsserviços" em três lacunas identificadas:

1. custos e fatores econômicos;
2. banco de dados compartilhado, autonomia de dados e uso de bancos em microsserviços;
3. decisões arquiteturais, padrões e trade-offs.

## Recorte

Foram priorizadas fontes entre 2021 e 2026, conforme o recorte definido para o projeto. Uma fonte localizada sobre gerenciamento de dados em microsserviços foi registrada como apoio conceitual, mas excluída do corpus principal porque o texto extraído indica publicação PVLDB 2020.

## Strings Usadas

```text
"2021 2026 microservices operational cost total cost of ownership software architecture PDF"
```

```text
"2021 2026 microservices shared database database per service academic paper PDF"
```

```text
"2021 2026 software architecture decision microservices cost trade-off paper PDF"
```

```text
"Cost Minimization in Multi-Cloud Systems with Runtime Microservice Re-orchestration" arxiv
```

```text
"database usage" microservices arxiv
```

```text
"microservice patterns" "quality trade-offs"
```

## Fontes Acrescentadas ao Corpus Principal

| ID | Fonte | Ano | Eixo principal | Uso recomendado |
|---|---|---:|---|---|
| LIT-011 | André et al. | 2025 | Banco de dados em microsserviços | Sustentar discussão sobre `database per service`, múltiplos bancos, autonomia de dados e dívida técnica de dados |
| LIT-012 | Waseem et al. | 2021 | Decisão arquitetural | Sustentar discussão sobre modelos de decisão, decomposição e atributos de qualidade |
| LIT-013 | Vale et al. | 2022 | Trade-offs arquiteturais | Sustentar matriz de decisão e relação entre padrões de microsserviços e atributos de qualidade |
| LIT-014 | Zambianco et al. | 2024 | Custo de infraestrutura | Sustentar dimensão econômica ligada a custo de cloud, alocação de recursos, QoS e reorquestração |

## Fonte Registrada Fora do Corpus Principal

| ID | Fonte | Ano | Decisão | Motivo |
|---|---|---:|---|---|
| LIT-010 | Laigner et al. | 2020 | Excluir do corpus principal | O artigo é útil conceitualmente, mas fica fora do recorte 2021-2026 |

## Síntese da Cobertura

A busca melhorou a cobertura sobre banco de dados em microsserviços e decisões arquiteturais. O ponto de banco compartilhado ainda deve ser tratado com cuidado: a literatura encontrada discute principalmente o princípio oposto, isto é, autonomia de dados, banco por serviço e múltiplas tecnologias de persistência. Isso é útil para a pesquisa porque o caso corporativo informado envolve microsserviços apontando para o mesmo banco, o que pode ser apresentado como tensão entre prática arquitetural recomendada e realidade organizacional.

A dimensão econômica passou a ter uma fonte direta sobre custo de infraestrutura em cloud. Ainda faltam fontes mais próximas de custo total de propriedade, custo de manutenção, custo de equipe e custo de retrabalho. Essa lacuna pode ser parcialmente compensada pelos dados internos autorizados, desde que agregados e anonimizados.

## Limitações da Busca

- A busca foi complementar e focada nas lacunas, não uma revisão sistemática completa.
- Parte das fontes está em arXiv; a versão de publicação deve ser conferida na normalização final das referências.
- Não foi localizada, nesta rodada, fonte forte e recente especificamente sobre "migração de microsserviços para monolito modular".
- Banco compartilhado aparece mais como anti-padrão ou tensão implícita do que como tema empírico central em artigos recentes.

## Próxima Ação Recomendada

Atualizar a matriz temática e iniciar a escrita da revisão de literatura com a lacuna explícita:

> há literatura consolidada sobre decomposição para microsserviços, complexidade operacional e autonomia de dados, mas há menor cobertura sobre reestruturações de microsserviços para monolito modular em sistemas corporativos que já operam com banco de dados compartilhado e precisam justificar a decisão por fatores técnicos, operacionais e econômicos.
