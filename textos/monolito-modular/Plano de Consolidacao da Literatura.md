# Plano de Consolidação da Literatura

Última atualização: 2026-06-12

## Objetivo

Consolidar a literatura inicial do tema "monolito modular x microsserviços" para sustentar a introdução, a revisão de literatura e a metodologia do artigo científico em formato IMRaD/ABNT.

Este plano segue o fluxo recomendado pela skill `academic-research-suite`, no modo de revisão de literatura: corpus, triagem, verificação, matriz temática, síntese e lacuna.

## Pergunta de Pesquisa Provisória

Quais fatores técnicos, operacionais e econômicos influenciam a decisão de migrar de uma arquitetura baseada em microsserviços para um monolito modular em sistemas corporativos?

## Variante Contextual

Como fatores técnicos, operacionais e econômicos influenciam a reestruturação arquitetural de microsserviços para monolito modular em um sistema corporativo com banco de dados compartilhado?

## Recorte Temporal

Publicações de 2021 a 2026.

Justificativa: o tema envolve práticas recentes de arquitetura, microsserviços, DevOps, observabilidade e reorganização arquitetural. Fontes anteriores a 2021 devem ser usadas apenas se forem conceitos fundamentais e, mesmo assim, fora do corpus principal.

## Corpus Atual

| ID | Fonte | Ano | Papel na revisão |
|---|---:|---:|---|
| LIT-001 | Faustino et al. | 2022 | Migração gradual, esforço de migração, monólito modular como etapa intermediária |
| LIT-002 | Su e Li | 2024 | Definição e contexto de monólito modular |
| LIT-004 | Waseem et al. | 2023 | Problemas, causas e soluções em sistemas de microsserviços |
| LIT-006 | Borowa, Ratkowski e Verdecchia | 2025 | Dívida técnica em arquitetura industrial de microsserviços |
| LIT-007 | Waseem et al. | 2021 | Natureza de issues em sistemas open source de microsserviços |
| LIT-008 | Soldani e Brogi | 2021 | Observabilidade, anomalias e análise de causa raiz em aplicações baseadas em serviços |
| LIT-009 | Sorgalla et al. | 2021 | DevOps, documentação arquitetural e complexidade em organizações pequenas/médias |
| LIT-011 | André et al. | 2025 | Uso de bancos de dados em microsserviços, autonomia de dados e combinações de tecnologias |
| LIT-012 | Waseem et al. | 2021 | Modelo de decisão para decomposição em microsserviços |
| LIT-013 | Vale et al. | 2022 | Trade-offs de padrões de microsserviços e atributos de qualidade |
| LIT-014 | Zambianco et al. | 2024 | Custo de infraestrutura cloud e reorquestração de microsserviços |

## Lacunas Iniciais do Corpus

O corpus atual já sustenta a discussão técnica e operacional, mas ainda está fraco em:

- dimensão econômica direta além de infraestrutura, como TCO, custo de equipe e custo de manutenção;
- banco de dados compartilhado em microsserviços como prática real, pois a literatura recente encontrada enfatiza mais autonomia de dados e banco por serviço;
- migração de microsserviços para monolito modular, pois a literatura tende a tratar o caminho inverso;
- estudos corporativos com dados de Azure DevOps ou ferramentas equivalentes;
- decisões arquiteturais em sistemas com equipes grandes e múltiplos perfis.

Essas lacunas não impedem o avanço. Elas podem se tornar parte da justificativa do estudo de caso.

## Estratégia de Consolidação

### Etapa 1 - Verificar e Classificar Fontes

Para cada artigo:

- confirmar título, autores, ano e URL;
- identificar tipo de publicação;
- classificar tipo de evidência;
- registrar método usado no estudo;
- registrar dimensão principal: técnica, operacional ou econômica;
- marcar relevância: alta, média ou baixa;
- registrar limitações.

Entregável:

`dados/literatura/triagem_monolito_modular.csv`

### Etapa 2 - Construir Matriz Temática

Cada fonte deve ser mapeada contra os temas:

- T1: benefícios esperados de microsserviços;
- T2: complexidade operacional;
- T3: dívida técnica e manutenção;
- T4: monólito modular como alternativa arquitetural;
- T5: migração e esforço de reestruturação;
- T6: observabilidade, falhas e causa raiz;
- T7: DevOps, equipe e organização;
- T8: custos e fatores econômicos;
- T9: banco de dados compartilhado/autonomia de dados;
- T10: lacuna sobre migração reversa.
- T11: decisões arquiteturais e trade-offs.

Entregável:

`textos/monolito-modular/Matriz de Literatura.md`

### Etapa 3 - Síntese por Temas

A revisão não deve resumir artigo por artigo. Deve sintetizar por eixo:

1. **Microsserviços e promessa arquitetural**
   - autonomia de implantação;
   - escalabilidade independente;
   - decomposição por domínio;
   - autonomia de equipes.

2. **Complexidade operacional dos microsserviços**
   - observabilidade;
   - rastreabilidade de falhas;
   - comunicação distribuída;
   - CI/CD;
   - coordenação entre serviços.

3. **Dívida técnica e manutenção**
   - dívida em sistemas distribuídos;
   - dependências entre serviços;
   - manutenção de múltiplos repositórios/pipelines;
   - custo de entendimento do sistema.

4. **Monólito modular**
   - modularidade interna;
   - redução de complexidade distribuída;
   - alternativa a microsserviços em certos contextos;
   - risco de regressão para monólito acoplado, se não houver disciplina modular.

5. **Fatores técnicos, operacionais e econômicos**
   - quando microsserviços fazem sentido;
   - quando monólito modular pode ser mais adequado;
   - papel de equipe, escala, domínio, banco de dados e custo.

6. **Lacuna de pesquisa**
   - predominância de estudos sobre monólito -> microsserviços;
   - menor volume de estudos sobre microsserviços -> monólito modular;
   - pouca evidência sobre sistemas corporativos com banco compartilhado;
   - oportunidade de estudo de caso com dados operacionais e survey.

Entregável futuro:

`textos/monolito-modular/Revisao de Literatura.md`

## Matriz de Qualidade Inicial

| Critério | Estado atual | Ação |
|---|---|---|
| Recorte 2021-2026 | Atendido | Manter filtro em novas buscas |
| Fontes open access | Atendido no corpus atual | Priorizar PDFs acessíveis |
| Mínimo de 5 fontes | Atendido | Corpus atual tem 11 fontes principais |
| Dimensão técnica | Forte | Consolidar conceitos |
| Dimensão operacional | Forte | Consolidar evidências de issues/observabilidade/DevOps |
| Dimensão econômica | Moderada | Zambianco 2024 cobre infraestrutura; ainda buscar TCO/manutenção |
| Banco compartilhado | Moderado | André 2025 sustenta autonomia de dados; banco compartilhado deve ser tratado como tensão/lacuna |
| Migração reversa | Fraco | Tratar como lacuna se não houver literatura suficiente |
| Decisões arquiteturais | Forte | Waseem 2021 e Vale 2022 sustentam trade-offs e atributos de qualidade |

## Próximas Buscas Prioritárias

Usar o Google Scholar ou bases acadêmicas com filtro desde 2021:

```text
"microservices" "operational cost"
```

```text
"microservices" "total cost of ownership"
```

```text
"microservices" "shared database"
```

```text
"database per service" "shared database" microservices
```

```text
"microservices to modular monolith"
```

```text
"microservices" "modular monolith" "case study"
```

```text
"software architecture decision" "microservices" "cost"
```

## Critérios de Prontidão Para Escrever a Revisão

A revisão de literatura pode começar quando:

- [x] houver pelo menos 5 fontes dentro do recorte temporal;
- [x] os temas principais estiverem definidos;
- [x] houver matriz temática inicial;
- [x] houver pelo menos 1 ou 2 fontes adicionais para dimensão econômica ou banco compartilhado, se possível;
- [x] houver decisão sobre tratar migração reversa como lacuna explícita;
- [ ] as fontes principais estiverem normalizadas em ABNT.

## Decisão Recomendada

Avançar para a escrita da revisão de literatura usando o corpus atual. A busca complementar já reduziu as lacunas de banco de dados, decisão arquitetural e custo de infraestrutura, mas ainda permanece aberta a lacuna sobre:

1. custo total de propriedade, custo de equipe e custo de manutenção;
2. banco de dados compartilhado como prática real em microsserviços;
3. migração de microsserviços para monólito modular.

Essas lacunas devem ser registradas explicitamente na revisão, pois justificam o estudo de caso aplicado com dados internos agregados e survey.
