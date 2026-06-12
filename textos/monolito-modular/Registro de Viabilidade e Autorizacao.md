# Registro de Viabilidade e Autorização

Data: 2026-06-12

## Contexto

Foi realizada validação inicial com o tech lead sobre a viabilidade de transformar o contexto de reestruturação arquitetural da equipe em objeto de pesquisa acadêmica.

## Status

O tema foi considerado viável para continuidade como estudo de caso aplicado.

## Autorizações e Diretrizes Informadas

| Item | Status | Observação |
|---|---|---|
| Realizar survey com profissionais da equipe | Autorizado | Aplicar com anonimização dos respondentes |
| Usar dados operacionais | Autorizado | Usar de forma agregada e anonimizada |
| Usar dados do Azure DevOps | Autorizado | Coletar métricas sem expor nomes de pessoas, sistemas sensíveis ou dados brutos internos |
| Usar dados de custo de nuvem | Autorizado | Preferir agregação por período, sistema, módulo ou categoria, evitando valores sensíveis desnecessários |
| Necessidade de autorização jurídica | Não necessária | Conforme orientação inicial do tech lead |
| Necessidade de anonimização | Obrigatória | Empresa, sistemas, pessoas e detalhes sensíveis devem ser anonimizados |

## Implicações Para a Pesquisa

A pesquisa pode avançar como estudo de caso aplicado de abordagem mista, combinando:

- revisão de literatura;
- survey com profissionais de TI;
- análise documental/arquitetural;
- dados operacionais do Azure DevOps;
- dados agregados de custo de nuvem;
- matriz de fatores técnicos, operacionais e econômicos.

## Limites de Uso dos Dados

Os dados devem ser tratados com os seguintes limites:

- não expor nomes de pessoas;
- não expor código-fonte;
- não expor nomes reais de sistemas, módulos ou projetos se forem sensíveis;
- não expor endpoints, credenciais, infraestrutura, IPs, URLs internas ou detalhes de segurança;
- não publicar dados financeiros brutos se não forem necessários;
- usar dados agregados por período, tipo de item, módulo anonimizado ou categoria;
- revisar o texto final para evitar identificação indireta da organização ou de equipes específicas.

## Forma Recomendada de Anonimização

| Informação real | Forma no artigo |
|---|---|
| Nome da organização | Organização corporativa / instituição analisada |
| Nome do sistema | Sistema Alfa / sistema corporativo analisado |
| Nome de módulos | Módulo A, Módulo B, Módulo C |
| Nome de pessoas | Perfil profissional ou grupo: dev, analista, QA, liderança |
| Times | Equipe 1, Equipe 2 ou agrupamento por função |
| Valores financeiros | Valores agregados, índices, percentuais ou faixas |
| Work items | Contagens e métricas agregadas |

## Próxima Ação

Formalizar o protocolo metodológico e preparar:

1. roteiro de survey;
2. lista de métricas do Azure DevOps;
3. lista de métricas de custo de nuvem;
4. matriz de anonimização;
5. estrutura de dataset.

## Observação

Este registro documenta orientação inicial de viabilidade. Antes da entrega final ou publicação externa, recomenda-se oferecer uma versão revisada do texto ao tech lead/liderança para verificar se a anonimização está adequada.
