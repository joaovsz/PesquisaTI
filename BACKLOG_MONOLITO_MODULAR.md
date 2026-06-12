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

O tema é viável porque há acesso a um contexto corporativo real em que equipes de TI discutem ou executam reestruturações entre microsserviços e monólitos. O caso possui potencial empírico por envolver:

- equipe de TI com desenvolvedores, analistas de negócio e liderança técnica;
- dados históricos no Azure DevOps;
- informações de esforço, tarefas, bugs, incidentes e possivelmente custos;
- contexto arquitetural relevante, incluindo microsserviços que compartilham o mesmo banco de dados;
- possibilidade de survey com profissionais envolvidos.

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

Fazer levantamento bibliográfico inicial no Google Scholar usando as strings de busca em:

`textos/monolito-modular/Strings de Busca Scholar.md`

O recorte temporal obrigatório da revisão é de 2021 a 2026.

Registrar os artigos encontrados em:

`dados/literatura/triagem_monolito_modular.csv`

## Tarefas Pendentes

### Decisão com Liderança

- [ ] Conversar com o tech lead sobre viabilidade do tema.
- [ ] Confirmar se é permitido usar dados agregados do Azure DevOps.
- [ ] Confirmar se é permitido aplicar survey com a equipe.
- [ ] Confirmar se a organização precisa ser anonimizada.
- [ ] Confirmar quais dados financeiros podem ser usados.
- [ ] Confirmar se jurídico/compliance precisa autorizar.

### Revisão de Literatura

- [ ] Buscar artigos no Google Scholar.
- [ ] Aplicar filtro temporal 2021-2026.
- [ ] Registrar no CSV de triagem.
- [ ] Selecionar 5 artigos fundamentais.
- [ ] Selecionar até 15 artigos complementares.
- [ ] Identificar autores e conceitos centrais.
- [ ] Mapear literatura sobre microsserviços.
- [ ] Mapear literatura sobre monólito modular.
- [ ] Mapear literatura sobre custos e complexidade operacional.
- [ ] Mapear literatura sobre banco de dados compartilhado em microsserviços.
- [ ] Mapear literatura sobre decisões arquiteturais.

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
- Solicitar autorização antes de usar dados internos.

## Prompt Sugerido Para a Próxima Sessão

```text
Use $academic-research-suite: ars-lit-review

Estamos na branch tema-monolito-modular. Leia BACKLOG_MONOLITO_MODULAR.md e textos/monolito-modular/Strings de Busca Scholar.md. Ajude a montar a revisão inicial de literatura para o tema: fatores técnicos, operacionais e econômicos na migração de microsserviços para monolito modular em sistema corporativo com banco compartilhado.
```
