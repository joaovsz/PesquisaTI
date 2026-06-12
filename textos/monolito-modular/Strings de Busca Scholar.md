# Strings de Busca - Google Scholar

Tema: microsserviços, monolito modular, migração arquitetural e fatores técnicos, operacionais e econômicos.

Recorte temporal obrigatório: publicações de 2021 a 2026.

## Pergunta de Pesquisa Provisória

Quais fatores técnicos, operacionais e econômicos influenciam a decisão de migrar de uma arquitetura baseada em microsserviços para um monolito modular em sistemas corporativos?

## Conceitos Centrais

| Conceito | Termos |
|---|---|
| Microsserviços | microservices, microservice architecture, service-oriented architecture |
| Monolito modular | modular monolith, modular monolithic architecture, modulith |
| Migração arquitetural | architecture migration, architectural refactoring, software architecture evolution |
| Complexidade operacional | operational complexity, deployment complexity, observability, distributed systems complexity |
| Custos | cost, maintenance cost, operational cost, infrastructure cost |
| Banco compartilhado | shared database, database per service, data ownership, distributed data management |
| Decisão arquitetural | architectural decision, software architecture decision, trade-off analysis |

## Strings Prioritárias

Use primeiro estas buscas no Google Scholar:

```text
"modular monolith" microservices
```

```text
"modular monolith" "microservices" "migration"
```

```text
"microservices" "modular monolith" "software architecture"
```

```text
"microservices" "operational complexity" "software architecture"
```

```text
"microservices" "maintenance cost" "software architecture"
```

```text
"microservices" "shared database"
```

```text
"database per service" "microservices" "shared database"
```

```text
"microservices" "technical debt" "migration"
```

```text
"software architecture decision" "microservices" "monolith"
```

```text
"monolith to microservices" "migration effort"
```

## Strings Para Lacuna de Pesquisa

Estas buscas ajudam a identificar se há pouca literatura sobre migração reversa:

```text
"microservices to monolith"
```

```text
"microservices to modular monolith"
```

```text
"reverse migration" microservices monolith
```

```text
"microservices" "modular monolith" "case study"
```

```text
"microservices" "monolith" "trade-offs" "case study"
```

## Strings Para Dimensão Econômica

```text
"microservices" "cost" "infrastructure"
```

```text
"microservices" "operational cost"
```

```text
"microservices" "total cost of ownership"
```

```text
"software architecture" "economic factors" microservices
```

```text
"software architecture" "cost benefit" microservices
```

## Strings Para Survey e Estudo de Caso

```text
"microservices" "survey" "software architecture"
```

```text
"microservices" "case study" "software architecture"
```

```text
"microservices migration" "case study"
```

```text
"software architecture decision" "case study" "microservices"
```

```text
"software architecture" "practitioner survey" microservices
```

## Critérios de Inclusão

Incluir artigos que atendam pelo menos um dos critérios:

- publicados entre 2021 e 2026;
- discutem microsserviços e seus trade-offs;
- comparam microsserviços com monólitos ou monólitos modulares;
- analisam migração arquitetural;
- discutem custos, manutenção, observabilidade, deploy ou complexidade operacional;
- discutem banco de dados compartilhado ou autonomia de dados em microsserviços;
- apresentam estudo de caso, survey ou avaliação empírica;
- ajudam a construir matriz de decisão arquitetural.

## Critérios de Exclusão

Excluir materiais que:

- tenham publicação anterior a 2021;
- sejam apenas posts opinativos sem base técnica ou acadêmica;
- discutam microsserviços sem relação com arquitetura, custo, manutenção ou migração;
- sejam específicos demais de uma tecnologia sem contribuição conceitual;
- não tenham acesso ao resumo ou texto completo;
- não possuam autoria ou fonte minimamente verificável.

## Campos Para Registrar na Triagem

Registrar os resultados em:

`dados/literatura/triagem_monolito_modular.csv`

Campos:

- ID
- string_busca
- titulo
- autores
- ano
- fonte
- url
- tipo
- resumo
- conceitos
- dimensao
- relevancia
- decisao
- observacoes

## Estratégia Recomendada

1. Buscar cada string prioritária no Google Scholar.
2. Filtrar por período desde 2021, quando a base permitir.
3. Registrar os 5 a 10 primeiros resultados relevantes por string.
4. Remover duplicados.
5. Classificar relevância como alta, média ou baixa.
6. Selecionar 5 artigos fundamentais.
7. Selecionar até 15 artigos complementares.
8. Fazer fichamento dos artigos selecionados.
