# Contextualização do Estudo e Diretrizes para a Pesquisa

Data do registro: 2026-06-18

## Finalidade

Este documento registra o contexto profissional disponível para a pesquisa e as
decisões metodológicas preliminares decorrentes desse contexto. Ele servirá como
insumo para elaborar posteriormente o protocolo definitivo, o questionário, o
plano de coleta e a revisão da introdução.

As informações ainda precisam ser confirmadas formalmente antes da coleta. O
acesso técnico a repositórios, ambientes e bancos de dados não substitui a
autorização institucional para uso acadêmico.

## Contexto Organizacional

O estudo está inserido em uma organização do setor de previdência complementar.
A equipe de Tecnologia da Informação possui estrutura hierárquica e diferentes
perfis profissionais, incluindo:

- coordenação;
- gerência;
- liderança técnica;
- desenvolvimento de software;
- análise de sistemas ou negócio;
- qualidade e testes.

Essa diversidade permite coletar percepções de diferentes etapas do processo de
desenvolvimento. Ao mesmo tempo, a hierarquia cria risco de constrangimento,
respostas socialmente desejáveis e identificação indireta dos participantes.
Consequentemente, a participação deverá ser voluntária, os gestores não deverão
ter acesso às respostas individuais e os resultados deverão ser apresentados em
grupos suficientemente amplos.

## Arquitetura Anterior

A solução anterior utiliza uma arquitetura baseada em microsserviços. Seus
repositórios estão disponíveis no GitLab e existem ambientes de teste,
homologação e produção executados no OpenShift.

A operação dessa arquitetura possui custo de infraestrutura da ordem de dezenas
de milhares de reais. Para fins acadêmicos, valores somente deverão ser usados
de forma agregada, anonimizada e expressamente autorizada. O ambiente anterior
permite coletar evidências operacionais reais, pois está em produção.

Entre as evidências potencialmente disponíveis estão:

- número de serviços e repositórios;
- pipelines e unidades implantáveis;
- frequência de implantação;
- falhas de pipeline;
- incidentes e hotfixes;
- bugs, retrabalho e itens reabertos;
- alterações que envolvem múltiplos repositórios;
- consumo agregado de infraestrutura;
- custos agregados do OpenShift;
- dependências entre serviços e banco de dados;
- percepção de profissionais que tiveram contato com a solução.

## Nova Arquitetura

A nova solução está sendo desenvolvida em repositórios no Azure DevOps. O
desenvolvimento é realizado principalmente por profissionais de nível pleno e
sênior que não participaram da construção da arquitetura anterior.

A solução nova possui ambientes de teste e homologação, mas ainda não está em
produção. Por esse motivo, ela permite avaliar estrutura, organização modular,
builds, testes e implantação em homologação, mas ainda não fornece evidências
sobre custo, estabilidade, incidentes ou desempenho em produção.

Entre as evidências potencialmente disponíveis estão:

- organização dos módulos;
- fronteiras e responsabilidades internas;
- dependências entre módulos;
- quantidade de repositórios e unidades implantáveis;
- complexidade dos pipelines;
- duração e estabilidade de builds e testes;
- bugs identificados em teste ou homologação;
- alterações que atravessam vários módulos;
- percepção dos profissionais que atuam na nova solução.

## Banco de Dados

Há acesso ao banco de dados do ambiente de homologação. Esse acesso pode apoiar
a análise do acoplamento de dados, desde que se limite preferencialmente a
metadados e estruturas técnicas, tais como:

- schemas;
- tabelas;
- chaves estrangeiras;
- views;
- procedures;
- dependências entre objetos;
- objetos acessados por mais de um serviço ou módulo.

Não deverão ser coletados ou incluídos no repositório dados pessoais,
previdenciários, financeiros ou cadastrais. Mesmo em homologação, deve-se assumir
que podem existir dados originados de produção ou capazes de identificar pessoas.
Consultas para a pesquisa deverão ser somente leitura, autorizadas e restritas ao
mínimo necessário.

## Desenho Geral Recomendado

A pesquisa pode ser estruturada como estudo de caso corporativo de métodos mistos,
com três eixos complementares:

1. diagnóstico operacional e econômico da arquitetura anterior em produção;
2. avaliação estrutural da nova arquitetura em desenvolvimento;
3. levantamento da percepção dos profissionais, segmentado pelo contato efetivo
   com cada solução.

Não se deve tratar as duas arquiteturas como ambientes equivalentes. A anterior
possui histórico e operação produtiva; a nova ainda está em teste e homologação.
A integração dessas evidências deverá considerar explicitamente essa assimetria.

## Pergunta de Pesquisa Provisória Ajustada

> Quais fatores técnicos, operacionais, econômicos e humanos fundamentam a
> reestruturação de um sistema corporativo baseado em microsserviços com banco
> compartilhado para uma arquitetura modular ainda em desenvolvimento?

Essa formulação permite analisar a decisão e as evidências disponíveis sem
afirmar antecipadamente que a nova arquitetura já produziu benefícios em
produção.

## Proposições de Trabalho

Em vez de uma hipótese única e excessivamente conclusiva, recomenda-se trabalhar
inicialmente com duas proposições:

1. a arquitetura anterior apresenta complexidade operacional e custos associados
   à distribuição dos serviços, especialmente quando existe compartilhamento do
   banco de dados;
2. a nova arquitetura apresenta potencial estrutural para reduzir parte dessa
   complexidade, mas seus efeitos operacionais e econômicos em produção ainda não
   podem ser comprovados.

As proposições deverão ser confrontadas com dados. Elas podem ser sustentadas,
parcialmente sustentadas ou não sustentadas.

## Distinção Entre Pergunta Científica e Questionário

A pergunta de pesquisa orienta o trabalho do pesquisador e pode integrar diversas
dimensões. Ela não deve ser apresentada literalmente aos funcionários.

O questionário deverá usar frases curtas, linguagem baseada nas atividades do dia
a dia e rotas diferentes conforme a experiência do participante. Conceitos como
acoplamento, autonomia arquitetural, custo total de propriedade ou complexidade
distribuída deverão ser medidos por perguntas mais simples e por evidências
objetivas.

## Triagem Inicial do Participante

Antes das questões principais, o instrumento deverá identificar:

1. com qual solução o participante teve contato direto:
   - arquitetura anterior;
   - arquitetura nova;
   - ambas;
   - nenhuma;
2. em quais atividades participou:
   - desenvolvimento;
   - testes ou qualidade;
   - análise;
   - implantação ou infraestrutura;
   - suporte ou manutenção;
   - coordenação, liderança ou gestão.

Combinações de cargo, tempo de empresa e senioridade não deverão ser coletadas em
detalhe quando puderem identificar uma pessoa.

## Perguntas Candidatas Sobre a Arquitetura Anterior

Apresentar somente para quem teve contato direto com a solução anterior:

- É fácil localizar o serviço responsável por uma funcionalidade?
- Com que frequência uma alteração exige mudanças em mais de um repositório?
- É difícil identificar a origem de uma falha?
- Alterações no banco exigem coordenação entre vários componentes?
- O processo de implantação exige acompanhamento de várias aplicações?
- É necessário consultar mais de um serviço para analisar um problema?

## Perguntas Candidatas Sobre a Nova Arquitetura

Apresentar somente para quem teve contato direto com a nova solução:

- É fácil localizar o módulo responsável por uma funcionalidade?
- As responsabilidades dos módulos estão claras?
- É simples executar os testes da aplicação?
- As dependências entre os módulos são compreensíveis?
- O processo de build em homologação é fácil de executar?
- Uma alteração costuma ficar restrita a um único módulo?

## Formato das Respostas

Para afirmações de percepção, utilizar escala consistente:

1. discordo totalmente;
2. discordo;
3. neutro;
4. concordo;
5. concordo totalmente;
6. não sei avaliar ou não se aplica.

Para comportamentos observáveis, podem ser usadas faixas de frequência, por
exemplo: nunca, raramente, algumas vezes, frequentemente e sempre. O período de
referência deverá ser explícito para reduzir viés de memória.

## Perguntas Abertas

O questionário deve conter poucas perguntas abertas. Exemplos:

- Qual é a principal dificuldade que você encontra no sistema com o qual trabalha?
- Que aspecto da solução atual mais facilita o seu trabalho?

As respostas abertas deverão ser anonimizadas e analisadas por codificação
temática. Trechos publicados não poderão revelar projeto, cargo único, incidente
específico ou qualquer informação que permita identificar o participante.

## Evidências Que Não Devem Depender do Survey

O questionário não deve ser usado para determinar custo real, acoplamento técnico
ou desempenho. Essas dimensões deverão ser examinadas por evidências objetivas:

| Dimensão | Evidências candidatas |
|---|---|
| Custo da arquitetura anterior | custo mensal agregado do OpenShift e categorias autorizadas de consumo |
| Distribuição | quantidade de serviços, repositórios, pipelines e unidades implantáveis |
| Fluxo | lead time, cycle time, frequência de deploy e tempo de aprovação |
| Qualidade | bugs, hotfixes, itens reabertos, incidentes e falhas de pipeline |
| Acoplamento de código | alterações correlacionadas entre repositórios ou módulos |
| Acoplamento de dados | objetos compartilhados e dependências do banco |
| Estrutura nova | módulos, fronteiras, dependências, builds e testes em homologação |

## Comparações Permitidas

A pesquisa poderá comparar:

- organização estrutural dos serviços antigos e módulos novos;
- quantidade de repositórios e unidades implantáveis;
- dependências identificáveis;
- complexidade dos pipelines;
- experiência relatada por participantes com contato adequado;
- custo e complexidade operacional observados na arquitetura antiga;
- potencial técnico apresentado pela nova solução.

## Comparações Ainda Não Sustentadas

Enquanto a nova solução não possuir operação produtiva e período suficiente de
observação, a pesquisa não deverá afirmar que ela:

- reduz custos de produção;
- diminui incidentes;
- melhora desempenho em produção;
- aumenta disponibilidade;
- reduz definitivamente o esforço de manutenção;
- aumenta produtividade operacional.

Esses efeitos poderão ser tratados como expectativas, riscos ou temas para
avaliação futura, não como resultados comprovados.

## Fatores de Confusão

A interpretação deverá considerar:

- troca de GitLab por Azure DevOps;
- diferenças de maturidade entre os projetos;
- ausência de produção na nova arquitetura;
- equipes diferentes na construção das soluções;
- mudança de ferramentas, processos e padrões de desenvolvimento;
- curva de aprendizagem dos participantes;
- diferenças de escopo ou volume funcional;
- alterações simultâneas de infraestrutura e organização.

Esses fatores impedem atribuir automaticamente qualquer diferença observada
apenas à arquitetura.

## Cuidados Éticos e Organizacionais

- obter autorização institucional específica para cada fonte de dados;
- verificar exigências do comitê de ética da instituição de ensino;
- utilizar TCLE para participantes;
- garantir participação voluntária e direito de desistência;
- impedir acesso de gestores às respostas individuais;
- não coletar nomes, e-mails ou identificadores corporativos;
- armazenar dados brutos em local institucional seguro;
- não inserir código-fonte, dados do banco ou respostas brutas neste repositório;
- publicar apenas métricas agregadas;
- revisar risco de identificação indireta antes de divulgar setor, cargos e valores.

## Formulação Sintética do Estudo

O recorte metodologicamente mais defensável é:

> diagnóstico real da arquitetura anterior em produção, avaliação estrutural da
> nova arquitetura em desenvolvimento e análise segmentada da percepção dos
> profissionais, com triangulação das evidências e sem antecipar benefícios ainda
> não observados em produção.

## Próximas Decisões Para Retomada

Ao retomar a pesquisa, confirmar:

1. se a nova solução é formalmente definida como monólito modular;
2. quais pessoas tiveram contato com a solução antiga, a nova ou ambas;
3. quais métricas podem ser extraídas do GitLab, Azure DevOps e OpenShift;
4. quais dados de custo podem ser usados e em qual nível de agregação;
5. quais metadados do banco podem ser consultados;
6. se entrevistas são permitidas além do questionário;
7. qual período histórico estará disponível;
8. quais autorizações institucionais e acadêmicas são necessárias.
