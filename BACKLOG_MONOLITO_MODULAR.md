# Backlog - Tema Monolito Modular x Microsserviços

Última atualização: 2026-06-18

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

Fechar o desenho operacional da pesquisa antes de iniciar a coleta ou aplicar as
técnicas de análise apresentadas nas Aulas 06 e 07. A sequência está detalhada em:

`textos/monolito-modular/Plano de Evolucao da Pesquisa.md`

As prioridades imediatas são:

1. definir unidade de análise, períodos de comparação e variáveis;
2. concluir a revisão de literatura e normalizar as referências;
3. finalizar questionário, TCLE, plano de extração e dicionário de dados;
4. realizar o pré-teste;
5. somente então iniciar a coleta e as análises quantitativa e qualitativa.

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

- [x] Reescrever introdução do zero para o novo tema em `PesquisaV1.md`.
- [x] Contextualizar arquitetura corporativa.
- [x] Apresentar microsserviços e seus benefícios esperados.
- [x] Apresentar problemas de complexidade operacional.
- [x] Introduzir monolito modular.
- [x] Delimitar o problema no caso de banco de dados compartilhado.
- [x] Declarar pergunta de pesquisa.
- [x] Declarar objetivo geral e objetivos específicos.
- [x] Declarar justificativa acadêmica, prática e social.
- [x] Declarar hipótese de trabalho como proposição a ser confrontada com os dados.
- [ ] Revisar a introdução após a conclusão da revisão de literatura.

### Desenho Operacional da Pesquisa

- [ ] Definir a unidade de análise: sistema, módulo, serviço, período e equipe.
- [ ] Definir se haverá comparação antes/depois ou análise de fatores durante a reestruturação.
- [ ] Definir período pré-reestruturação, período de transição e período posterior, se aplicável.
- [ ] Operacionalizar cada conceito da hipótese em variáveis e indicadores observáveis.
- [ ] Definir população, amostra e critérios de inclusão/exclusão dos participantes.
- [ ] Adotar desenho misto convergente, com análise quantitativa e qualitativa independente seguida de triangulação.
- [ ] Definir critérios mínimos de completude e qualidade dos dados corporativos.

### Metodologia

- [x] Criar protocolo metodológico inicial.
- [ ] Definir período de análise dos dados do Azure DevOps.
- [ ] Definir quais work items serão coletados.
- [ ] Definir métricas quantitativas.
- [ ] Definir dimensões do survey.
- [ ] Criar questionário.
- [ ] Definir critérios de anonimização.
- [ ] Criar matriz de análise técnico-operacional-econômica.
- [ ] Elaborar o TCLE e confirmar exigências do comitê de ética da instituição.
- [ ] Criar cronograma de coleta.
- [ ] Criar dicionário de dados e regras para valores ausentes.
- [ ] Realizar pré-teste dos instrumentos e registrar os ajustes.

### Coleta

- [ ] Extrair dados do Azure DevOps, se autorizado.
- [ ] Agregar dados por módulo, período ou tipo de item.
- [ ] Aplicar survey, se autorizado.
- [ ] Consolidar respostas.
- [ ] Cruzar percepção da equipe com métricas operacionais.

### Análise Quantitativa - Aula 06

- [ ] Validar tipos, duplicidades, valores ausentes e consistência temporal do dataset.
- [ ] Produzir frequências e percentuais para variáveis categóricas.
- [ ] Produzir mediana, intervalo interquartil, média e desvio padrão quando adequados.
- [ ] Normalizar métricas por período, módulo ou volume de trabalho quando necessário.
- [ ] Criar pelo menos duas visualizações alinhadas à pergunta de pesquisa.
- [ ] Avaliar testes inferenciais somente após verificar tamanho da amostra, independência e pressupostos.
- [ ] Evitar interpretar correlação como causalidade.
- [ ] Redigir resultados quantitativos separando descrição de interpretação.

### Análise Qualitativa - Aula 07

- [ ] Preparar corpus anonimizado das respostas abertas ou entrevistas autorizadas.
- [ ] Definir unidade de codificação e elaborar codebook inicial.
- [ ] Realizar codificação inicial linha a linha.
- [ ] Agrupar códigos em categorias relacionadas às dimensões técnica, operacional e econômica.
- [ ] Procurar casos negativos ou evidências que contradigam a hipótese.
- [ ] Validar uma amostra da codificação por revisão de outra pessoa, se viável.
- [ ] Selecionar citações anonimizadas sem permitir identificação indireta.
- [ ] Manter trilha de auditoria das decisões de codificação.

### Integração, Resultados e Discussão

- [ ] Triangular métricas, respostas dos profissionais, documentos internos e literatura.
- [ ] Classificar convergências, divergências e evidências insuficientes.
- [ ] Preencher a matriz final de decisão arquitetural.
- [ ] Redigir a seção de resultados sem antecipar interpretações causais.
- [ ] Discutir os achados à luz da revisão de literatura.
- [ ] Revisitar a hipótese: sustentada, parcialmente sustentada ou não sustentada.
- [ ] Declarar limitações, validade e possibilidade de transferência dos achados.
- [ ] Redigir conclusão e recomendações restritas ao caso estudado.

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
| `textos/monolito-modular/Contextualizacao do Estudo e Diretrizes para Pesquisa.md` | Registra o contexto corporativo, o desenho ajustado, as perguntas candidatas e os limites das conclusões |
| `textos/monolito-modular/Plano de Evolucao da Pesquisa.md` | Organiza as fases necessárias entre o desenho operacional, a coleta, a análise e a redação final |

## Prompt Sugerido Para a Próxima Sessão

```text
Use $academic-research-suite: ars-lit-review

Estamos na branch tema-monolito-modular. Leia BACKLOG_MONOLITO_MODULAR.md, textos/monolito-modular/Matriz de Literatura.md e textos/monolito-modular/Relatorio de Busca Complementar.md. Ajude a escrever a revisão inicial de literatura para o tema: fatores técnicos, operacionais e econômicos na migração de microsserviços para monolito modular em sistema corporativo com banco compartilhado.
```
