# Backlog do Projeto de Pesquisa

Última atualização: 2026-06-11

## Objetivo do Projeto

Produzir um artigo científico em estrutura IMRaD e formatação ABNT sobre vulnerabilidades em aplicações web geradas por IA a partir de prompts de usuários inexperientes.

Pergunta de pesquisa atual:

> Como o uso de prompts por usuários inexperientes influencia a geração de vulnerabilidades em aplicações web criadas por plataformas AI app builders?

Hipótese atual:

> Prompts formulados por usuários inexperientes, especialmente quando vagos, incompletos ou sem requisitos explícitos de segurança, tendem a produzir aplicações web com maior incidência ou severidade de vulnerabilidades classificáveis por OWASP Top 10 e CWE.

## Estado Atual

- Repositório Git inicializado na branch `main`.
- PDFs de aulas e literaturas versionados.
- Extração automática de PDFs configurada e executada.
- Introdução da pesquisa escrita em arquivo separado.
- Referências preliminares organizadas em arquivo separado.
- Skill `academic-research-suite` instalada no Codex, mas só deve aparecer após reiniciar/abrir nova sessão.

## Arquivos Principais

| Arquivo | Finalidade |
|---|---|
| `Projeto de Pesquisa.md` | Documento principal de controle e consolidação das fases |
| `Plano de Ação Reestruturação Projeto Pesquisa.md` | Plano original baseado no feedback do professor |
| `textos/Introducao da Pesquisa.md` | Introdução formal da pesquisa, versão 1 |
| `textos/Referencias.md` | Referências preliminares em formato acadêmico aproximado ABNT |
| `BACKLOG.md` | Estado do projeto e próximas tarefas |
| `requirements.txt` | Bibliotecas Python para leitura de PDFs |
| `scripts/extrair_pdfs.py` | Script para extrair texto dos PDFs |
| `extracts/` | Textos extraídos dos PDFs de aulas e literaturas |
| `aulas/` | PDFs das aulas |
| `literaturas/` | PDFs dos artigos e materiais de referência |
| `done/Projeto de Pesquisa Metodologia e Coleta.md` | Versão anterior do projeto/metodologia |

## Commits Realizados

| Commit | Descrição |
|---|---|
| `fcdf366` | `docs: inicia reestruturacao do projeto de pesquisa` |
| `63b116f` | `docs: consolida introducao e extracao de pdfs` |
| `8bdc391` | `docs: escreve introducao da pesquisa` |
| `0752660` | `docs: organiza referencias da pesquisa` |

## Decisões Tomadas

- O trabalho deve seguir estrutura de artigo científico no modelo IMRaD:
  - Introdução
  - Métodos
  - Resultados
  - Discussão
- A formatação, citações e referências devem seguir ABNT, conforme aulas.
- A revisão de literatura deve vir antes da metodologia.
- OWASP Top 10:2021 foi mantido como baseline provisório porque está alinhado com o plano e com a literatura usada.
- CWE será usada como taxonomia de fraquezas de software.
- SAST será usado como ferramenta automatizada, com validação manual por checklist OWASP.
- A amostra experimental proposta é de 10 aplicações web geradas por uma mesma plataforma AI app builder.
- A complexidade dos prompts será classificada por pontuação objetiva e contagem de palavras.

## Feito

- [x] Ler plano de ação e feedback do professor.
- [x] Inicializar Git no projeto.
- [x] Criar documento principal `Projeto de Pesquisa.md`.
- [x] Criar estrutura de fases conforme aulas 02 a 05.
- [x] Instalar bibliotecas para leitura automática de PDF:
  - `pypdf`
  - `pdfplumber`
- [x] Criar `requirements.txt`.
- [x] Criar `scripts/extrair_pdfs.py`.
- [x] Extrair textos dos PDFs para `extracts/`.
- [x] Escrever introdução em `textos/Introducao da Pesquisa.md`.
- [x] Criar referências preliminares em `textos/Referencias.md`.
- [x] Instalar skill externa `academic-research-suite`.

## Próximo Passo Imediato

Criar a revisão de literatura em arquivo separado:

`textos/Revisao de Literatura.md`

Estrutura recomendada:

1. Geração de código por IA e AI app builders.
2. Democratização do desenvolvimento e vibe coding.
3. Segurança em aplicações web: OWASP Top 10 e CWE.
4. SAST e auditoria manual de código.
5. Vulnerabilidades em código gerado por LLMs.
6. Lacuna de pesquisa consolidada.

Prompt sugerido para a próxima sessão:

```text
Use $academic-research-suite: ars-lit-review

Com base em textos/Introducao da Pesquisa.md, textos/Referencias.md, Projeto de Pesquisa.md e extracts/, escreva textos/Revisao de Literatura.md seguindo o padrão das aulas: revisão crítica, não apenas resumo, com citações autor-data em ABNT e foco em OWASP, CWE, SAST, LLMs, AI app builders, vibe coding e usuários inexperientes.
```

## Tarefas Pendentes

### Revisão de Literatura

- [ ] Criar `textos/Revisao de Literatura.md`.
- [ ] Desenvolver seção sobre geração de código por IA.
- [ ] Desenvolver seção sobre AI app builders e vibe coding.
- [ ] Desenvolver seção sobre usuários inexperientes, automation bias e overreliance.
- [ ] Desenvolver seção sobre OWASP Top 10 e CWE.
- [ ] Desenvolver seção sobre SAST e auditoria manual.
- [ ] Desenvolver seção sobre vulnerabilidades em código gerado por LLMs.
- [ ] Consolidar lacuna de pesquisa ao final da revisão.
- [ ] Verificar se todas as afirmações relevantes têm citação.

### Referências

- [ ] Normalizar todas as referências no padrão ABNT final.
- [ ] Confirmar DOI/URL de Adam (2026), se houver.
- [ ] Confirmar venue/DOI de Wang et al. sobre CodeSecEval.
- [ ] Confirmar URL/arXiv de Cotroneo, Improta e Liguori (2025).
- [ ] Decidir se Gandhi (2026) será usado como fonte principal ou apenas apoio contextual.
- [ ] Registrar versão exata da CWE usada na coleta.
- [ ] Decidir definitivamente entre OWASP Top 10:2021 e OWASP Top 10:2025.

### Metodologia

- [ ] Criar `textos/Metodologia.md` ou revisar a metodologia no documento principal.
- [ ] Definir plataforma AI app builder principal.
- [ ] Definir stack esperada, se a plataforma permitir.
- [ ] Definir ferramenta SAST principal conforme stack.
- [ ] Definir critérios de inclusão e exclusão finais.
- [ ] Formalizar relação causal prompt -> código -> vulnerabilidade.
- [ ] Formalizar protocolo experimental.

### Coleta e Pré-Teste

- [ ] Criar prompts experimentais para baixa, média e alta complexidade.
- [ ] Gerar APP-01 e APP-02 para pré-teste.
- [ ] Executar SAST no pré-teste.
- [ ] Aplicar checklist OWASP manual.
- [ ] Registrar achados brutos, falsos positivos e vulnerabilidades confirmadas.
- [ ] Preencher tabela quantitativa do pré-teste.
- [ ] Justificar tamanho do pré-teste, se permanecer reduzido.

### Escrita Final do Artigo

- [ ] Consolidar Introdução + Revisão + Metodologia em um artigo único.
- [ ] Criar resumo e palavras-chave.
- [ ] Criar Resultados após coleta.
- [ ] Criar Discussão após análise.
- [ ] Criar Conclusão.
- [ ] Fazer revisão ABNT.
- [ ] Fazer revisão de coerência entre pergunta, objetivos, metodologia e resultados.

## Comandos Úteis

Extrair PDFs novamente:

```bash
python3 scripts/extrair_pdfs.py
```

Ver status do Git:

```bash
git status --short
```

Ver últimos commits:

```bash
git log --oneline -5
```

Instalar dependências de PDF em outro ambiente:

```bash
python3 -m pip install --user -r requirements.txt
```

## Observações para a Próxima Sessão

- Reiniciar/abrir uma nova sessão do Codex para a skill `academic-research-suite` aparecer.
- Começar pela revisão de literatura, não pela metodologia.
- Manter o estilo de artigo científico, não monografia longa.
- Usar citações ABNT autor-data.
- Não avançar para coleta antes de fechar Introdução e Revisão de Literatura, pois a Aula 04 exige validação desses capítulos antes da metodologia.
