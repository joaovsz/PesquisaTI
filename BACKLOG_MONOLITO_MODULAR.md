# Backlog - Tema Monolito Modular x Microsserviços

Última atualização: 2026-06-12

Branch atual:

```text
tema-monolito-modular
```

## Objetivo da Branch

Recomeçar o projeto de pesquisa com o tema de reestruturação arquitetural entre microsserviços e monolito modular, preservando as aulas, scripts e infraestrutura já criados no repositório.

## Tema Provisório

Análise de fatores técnicos, operacionais e econômicos na reestruturação de microsserviços para monolito modular em um sistema corporativo.

## Pergunta de Pesquisa Provisória

Quais fatores técnicos, operacionais e econômicos influenciam a decisão de migrar de uma arquitetura baseada em microsserviços para um monolito modular em sistemas corporativos?

## Variante Mais Aderente ao Contexto Real

Como fatores técnicos, operacionais e econômicos influenciam a reestruturação arquitetural de microsserviços para monolito modular em um sistema corporativo com banco de dados compartilhado?

## Justificativa Inicial

O tema foi validado com o tech lead como viável para estudo acadêmico, desde que os dados sejam anonimizados. Há acesso a um contexto corporativo real em que equipes de TI discutem ou executam reestruturações entre microsserviços e monólitos. O caso possui potencial empírico por envolver:

- equipe de TI com desenvolvedores, analistas de negócio e liderança técnica;
- dados históricos no Azure DevOps;
- informações de esforço, tarefas, bugs, incidentes e possivelmente custos;
- contexto arquitetural relevante, incluindo microsserviços que compartilham o mesmo banco de dados;
- possibilidade de survey com profissionais envolvidos.
- autorização para uso de dados agregados de custo de nuvem.

## Hipótese Inicial

Em sistemas corporativos nos quais microsserviços compartilham o mesmo banco de dados e não possuem autonomia operacional plena, a adoção de monolito modular pode reduzir complexidade operacional, custos de manutenção e esforço de coordenação sem eliminar a modularidade interna do sistema.

## Tipo de Pesquisa Proposto

Estudo de caso aplicado, de abordagem mista, combinando:

- revisão de literatura;
- análise documental;
- levantamento de métricas do Azure DevOps;
- survey com profissionais de TI;
- matriz comparativa de fatores técnicos, operacionais e econômicos.

## Próximo Passo Imediato

Consolidar a literatura inicial usando:

`textos/monolito-modular/Plano de Consolidacao da Literatura.md`

e

`textos/monolito-modular/Strings de Busca Scholar.md`

O recorte temporal obrigatório da revisão é de 2021 a 2026.

Os artigos encontrados devem ser registrados em:

`dados/literatura/triagem_monolito_modular.csv`

A matriz temática da literatura está em:

`textos/monolito-modular/Matriz de Literatura.md`

## Tarefas Pendentes

### Decisão com Liderança

- [x] Conversar com o tech lead sobre viabilidade do tema.
- [x] Confirmar se é permitido usar dados agregados do Azure DevOps.
- [x] Confirmar se é permitido aplicar survey com a equipe.
- [x] Confirmar se a organização precisa ser anonimizada.
- [x] Confirmar quais dados financeiros podem ser usados.
- [x] Confirmar se jurídico/compliance precisa autorizar.
- [x] Registrar autorização e limites em `textos/monolito-modular/Registro de Viabilidade e Autorizacao.md`.

### Revisão de Literatura

- [x] Buscar artigos iniciais no Google Scholar/arXiv.
- [x] Aplicar filtro temporal 2021-2026.
- [x] Registrar corpus inicial no CSV de triagem.
- [x] Selecionar 5 artigos fundamentais.
- [x] Selecionar até 15 artigos complementares.
- [x] Identificar autores e conceitos centrais.
- [x] Mapear literatura inicial sobre microsserviços.
- [x] Mapear literatura inicial sobre monólito modular.
- [x] Mapear literatura inicial sobre complexidade operacional.
- [x] Buscar mais fontes sobre custos e fatores econômicos.
- [x] Buscar mais fontes sobre banco de dados compartilhado em microsserviços.
- [x] Buscar literatura sobre decisões arquiteturais.
- [x] Registrar busca complementar em `textos/monolito-modular/Relatorio de Busca Complementar.md`.
- [ ] Normalizar referências principais em ABNT.
- [ ] Escrever `textos/monolito-modular/Revisao de Literatura.md`.

### Introdução

- [ ] Reescrever introdução do zero para o novo tema.
- [ ] Contextualizar arquitetura corporativa.
- [ ] Apresentar microsserviços e seus benefícios esperados.
- [ ] Apresentar problemas de complexidade operacional.
- [ ] Introduzir monolito modular.
- [ ] Delimitar o problema no caso de banco de dados compartilhado.
- [ ] Declarar pergunta de pesquisa.
- [ ] Declarar objetivo geral e objetivos específicos.
- [ ] Declarar justificativa acadêmica, prática e social.

### Metodologia

- [x] Criar protocolo metodológico inicial.
- [ ] Definir período de análise dos dados do Azure DevOps.
- [ ] Definir quais work items serão coletados.
- [ ] Definir métricas quantitativas.
- [ ] Definir dimensões do survey.
- [ ] Criar questionário.
- [ ] Definir critérios de anonimização.
- [ ] Criar matriz de análise técnico-operacional-econômica.

### Coleta

- [ ] Extrair dados do Azure DevOps, se autorizado.
- [ ] Agregar dados por módulo, período ou tipo de item.
- [ ] Aplicar survey, se autorizado.
- [ ] Consolidar respostas.
- [ ] Cruzar percepção da equipe com métricas operacionais.

## Dados Possíveis do Azure DevOps

| Categoria | Exemplos |
|---|---|
| Fluxo | lead time, cycle time, quantidade de tarefas concluídas |
| Qualidade | bugs, retrabalho, incidentes, hotfixes |
| Esforço | horas estimadas, horas realizadas, story points |
| Entrega | frequência de deploy, PRs, tempo de aprovação |
| Manutenção | tarefas por módulo, débito técnico, dependências |
| Custo | horas por tipo de demanda, custo agregado, se permitido |

## Cuidados Éticos e de Confidencialidade

- Não expor nome de pessoas.
- Não expor código-fonte.
- Não expor nomes sensíveis de sistemas.
- Não expor valores financeiros brutos sem autorização.
- Não expor endpoints, credenciais, infraestrutura ou informações estratégicas.
- Trabalhar com dados agregados e anonimizados.
- Usar dados internos conforme autorização inicial do tech lead.
- Revisar o texto final para evitar identificação indireta da organização.

## Arquivos Metodológicos

| Arquivo | Finalidade |
|---|---|
| `textos/monolito-modular/Registro de Viabilidade e Autorizacao.md` | Documenta viabilidade, autorizações e limites informados pelo tech lead |
| `textos/monolito-modular/Protocolo Metodologico Inicial.md` | Define desenho metodológico, fontes de dados, métricas e estratégia de análise |

## Prompt Sugerido Para a Próxima Sessão

```text
Use $academic-research-suite: ars-lit-review

Estamos na branch tema-monolito-modular. Leia BACKLOG_MONOLITO_MODULAR.md, textos/monolito-modular/Matriz de Literatura.md e textos/monolito-modular/Relatorio de Busca Complementar.md. Ajude a escrever a revisão inicial de literatura para o tema: fatores técnicos, operacionais e econômicos na migração de microsserviços para monolito modular em sistema corporativo com banco compartilhado.
```
