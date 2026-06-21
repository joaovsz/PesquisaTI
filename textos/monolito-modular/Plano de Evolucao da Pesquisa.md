# Plano de Evolução da Pesquisa

Última atualização: 2026-06-18

## Estado Atual

A pesquisa possui tema, pergunta, hipótese, introdução inicial, corpus bibliográfico,
matriz de literatura, autorização corporativa preliminar e protocolo metodológico.
Ainda não possui desenho operacional fechado, instrumentos finalizados, pré-teste,
dataset de pesquisa ou análise de resultados.

As Aulas 06 e 07 são etapas posteriores à coleta. Elas orientam, respectivamente,
a análise quantitativa e a análise qualitativa. Portanto, não é metodologicamente
válido escolher testes estatísticos ou categorias finais antes de definir variáveis,
amostra, períodos, instrumentos e critérios de análise.

## Desenho Misto Proposto

Adotar um estudo de caso de métodos mistos com desenho convergente:

1. analisar dados quantitativos corporativos e do survey;
2. analisar separadamente respostas abertas ou entrevistas autorizadas;
3. integrar os resultados em uma matriz de triangulação;
4. confrontar as evidências integradas com a hipótese e a literatura.

Esse desenho é adequado à pergunta porque os fatores técnicos, operacionais e
econômicos não são representados por uma única métrica. A decisão arquitetural
precisa ser examinada por meio de registros observáveis e da experiência dos
profissionais envolvidos.

## Fase 1 - Fechar o Objeto e as Variáveis

### Decisões obrigatórias

- unidade de análise: sistema, módulos e serviços incluídos;
- marco da reestruturação arquitetural;
- períodos disponíveis antes, durante e depois da mudança;
- população de profissionais elegíveis;
- dados confiáveis disponíveis no Azure DevOps e na nuvem;
- possibilidade de entrevista, além do survey já autorizado.

### Operacionalização inicial

| Conceito | Indicadores candidatos | Fonte |
|---|---|---|
| Complexidade operacional | incidentes, hotfixes, tempo de resolução, dificuldade percebida de diagnóstico | Azure DevOps e survey |
| Manutenção | bugs, itens reabertos, retrabalho, tarefas de dívida técnica, esforço percebido | Azure DevOps e survey |
| Coordenação | dependências entre itens/equipes, tempo de aprovação, percepção de comunicação | Azure DevOps e survey |
| Entrega | cycle time, lead time, frequência de deploy, tempo de aprovação de PR | Azure DevOps/pipelines |
| Custo | custo mensal normalizado, compute, storage, database, network e esforço de equipe | nuvem e Azure DevOps |
| Autonomia arquitetural | dependências de implantação, compartilhamento de dados e evolução independente | documentos e survey |
| Clareza modular | entendimento de fronteiras, acoplamento e localização das responsabilidades | documentos e survey |

Essa tabela é preliminar. Cada indicador só deverá permanecer se houver definição
reproduzível, fonte confiável e cobertura suficiente no período selecionado.

## Fase 2 - Concluir a Base Teórica

1. normalizar as referências principais em ABNT;
2. completar os fichamentos exigidos pela Aula 03;
3. escrever a revisão por temas, e não por artigo;
4. explicitar convergências, contradições e lacunas;
5. revisar a introdução após a síntese da literatura.

O resultado esperado é `Revisao de Literatura.md`, contendo a sustentação dos
conceitos que serão medidos e a justificativa da lacuna investigada.

## Fase 3 - Finalizar a Metodologia e os Instrumentos

### Entregáveis

- seção metodológica completa;
- questionário com itens Likert e perguntas abertas;
- TCLE;
- critérios de inclusão e exclusão;
- plano de extração do Azure DevOps;
- template de custos de nuvem;
- dicionário de dados;
- codebook qualitativo inicial baseado nos conceitos da pesquisa;
- cronograma de coleta e plano de armazenamento seguro.

O questionário deve ser curto, usar uma direção consistente na escala e evitar
itens duplos, por exemplo, perguntas que meçam custo e manutenção na mesma frase.
Perguntas abertas devem permitir evidências contrárias à hipótese.

## Fase 4 - Pré-teste

1. testar o questionário com 3 a 5 participantes, quando viável;
2. medir tempo de resposta e identificar ambiguidades;
3. executar uma extração piloto de pequeno período;
4. verificar ausência de duplicidades, campos vazios e mudanças de classificação;
5. testar anonimização e risco de identificação indireta;
6. registrar problemas, decisões e alterações realizadas.

A coleta definitiva só começa depois da aprovação dos instrumentos ajustados.

## Fase 5 - Coleta

Priorizar dados secundários já existentes. Extrair primeiro os dados corporativos,
avaliar sua qualidade e depois aplicar o survey. Isso evita solicitar percepções
sobre dimensões que não poderão ser confrontadas com nenhuma evidência observável.

Todos os arquivos de trabalho devem usar identificadores anônimos. Dados brutos
sensíveis não devem ser incluídos no repositório da pesquisa.

## Fase 6 - Análise Quantitativa

A análise inicial deverá ser descritiva:

- contagens, frequências e percentuais;
- mediana e intervalo interquartil para distribuições assimétricas;
- média e desvio padrão quando a distribuição e a escala permitirem;
- séries mensais e taxas normalizadas pelo volume de trabalho;
- gráficos de barras, linhas e dispersão conforme a variável analisada.

Não se deve selecionar automaticamente teste t, correlação ou regressão apenas
porque aparecem na Aula 06. Testes inferenciais dependem de uma comparação válida,
tamanho de amostra suficiente e verificação de pressupostos. Em uma equipe pequena,
as respostas Likert devem ser tratadas prioritariamente com frequências, mediana e
intervalo interquartil. O p-valor, se aplicável, deverá ser acompanhado de tamanho
de efeito e interpretação compatível com o desenho observacional.

## Fase 7 - Análise Qualitativa

Aplicar análise de conteúdo às respostas textuais:

1. leitura e familiarização com o corpus;
2. codificação inicial linha a linha;
3. agrupamento dos códigos em categorias;
4. revisão da coerência interna e distinção entre categorias;
5. busca ativa de casos negativos;
6. seleção de trechos anonimizados;
7. registro de todas as decisões em trilha de auditoria.

As dimensões técnica, operacional e econômica podem orientar o codebook inicial,
mas categorias emergentes não devem ser descartadas por não confirmarem a hipótese.

## Fase 8 - Integração e Redação

Construir uma matriz de triangulação com o seguinte formato:

| Fator | Evidência quantitativa | Evidência qualitativa | Literatura | Julgamento |
|---|---|---|---|---|
| A preencher | A preencher | A preencher | A preencher | convergente, divergente ou insuficiente |

Na seção de resultados, apresentar os achados sem extrapolar causalidade. Na
discussão, interpretar convergências e divergências em relação à literatura e ao
contexto do caso. Ao final, classificar a hipótese como sustentada, parcialmente
sustentada ou não sustentada pelas evidências disponíveis.

## Próxima Entrega Concreta

Antes de criar gráficos ou códigos qualitativos, produzir um documento de
especificação da coleta contendo:

1. marco e períodos da reestruturação;
2. sistemas, módulos e serviços incluídos;
3. população e amostra do survey;
4. inventário dos campos disponíveis no Azure DevOps e custos de nuvem;
5. tabela final de variáveis, fórmulas e fontes.

Esse documento desbloqueia a metodologia definitiva, o questionário e o plano de
análise.
