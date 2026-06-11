# **Artigo Científico: Metodologia e Planejamento de Coleta**

## **1\. Revisão de Literatura e Lacuna de Pesquisa**

Embora a literatura recente já documente extensivamente a presença de vulnerabilidades (CWE) em códigos gerados por Large Language Models (LLMs) (Wang et al., 2024; Cotroneo et al., 2025\) e discuta o impacto da IA na curva de aprendizado de desenvolvedores juniores através do fenômeno do vibe coding (Adam, 2026; Gadde, 2025), a intersecção prática desses fatores no desenvolvimento web de ponta a ponta permanece inexplorada. Há uma notável escassez de investigações empíricas que analisem a superfície de ataque e as vulnerabilidades de segurança injetadas em aplicações web completas, geradas de forma autônoma por plataformas AI app builders quando alimentadas exclusivamente por prompts formulados por usuários inexperientes.

## **2\. Metodologia (O "Como" da Pesquisa)**

**Tipo e Abordagem:** Esta pesquisa caracteriza-se como um estudo de métodos mistos, combinando Design Science Research (DSR) e Pesquisa Experimental. O objetivo é explicativo e aplicado, buscando compreender as relações de causa e efeito na injeção de vulnerabilidades ao utilizar AI app builders.  
**Universo e Amostra:** O universo da pesquisa é composto por aplicações web geradas por plataformas no-code assistidas por IA. A amostra, selecionada por conveniência e julgamento estruturado, consistirá em projetos de software existentes gerados por "vibe coders" (dados secundários) e um conjunto de 10 aplicações geradas em ambiente controlado utilizando prompts comuns de usuários leigos.  
**Instrumentos:** Para a coleta de dados, utilizar-se-á um Protocolo de Avaliação de Segurança baseado no OWASP Top 10 e no Common Weakness Enumeration (CWE). Serão empregadas ferramentas automatizadas de Static Application Security Testing (SAST) para escaneamento de código estático e checklists manuais de auditoria.  
**Procedimentos:** A coleta será realizada em um ambiente de sandbox isolado. Os projetos selecionados serão submetidos às ferramentas de SAST para catalogação das falhas. Em seguida, os prompts que originaram tais códigos serão analisados qualitativamente para identificar padrões de abstração técnica que culminaram nas vulnerabilidades.  
**Análise:** Os dados quantitativos (frequência e severidade das vulnerabilidades) serão analisados através de estatística descritiva, utilizando planilhas estruturadas para mapear a incidência de cada CWE. Os dados qualitativos passarão por análise de conteúdo para relacionar o viés de automação do usuário inexperiente ao risco gerado.

## **3\. Planejamento da Coleta de Dados (Mãos à Obra)**

A coleta de dados priorizará a análise de projetos e repositórios existentes, avançando posteriormente para a fase experimental de geração de aplicações. O protocolo a seguir garante o rigor necessário para o DSR e o experimento.

### **3.1. Cronograma de Execução**

| Fase da Coleta | Ação Principal | Prazo Estimado   |
| :---- | :---- | :---- |
| 1\. Pré-teste (Piloto) | Avaliar 2 aplicações web geradas por IA para validar as ferramentas SAST e o protocolo OWASP. | Semana 1 |
| 2\. Coleta de Dados Secundários | Mapeamento e escaneamento de projetos open-source e repositórios criados com vibe coding. | Semanas 2 a 3 |
| 3\. Execução do Experimento | Geração de aplicações em laboratório simulando prompts de usuários inexperientes e escaneamento. | Semanas 4 a 5 |
| 4\. Estruturação do Dataset | Consolidação das vulnerabilidades encontradas em planilhas tabulares para análise descritiva. | Semana 6 |

### **3.2. Estrutura do Dataset (Planilha de Análise)**

Para a catalogação quantitativa, será utilizada uma estrutura de dados com as seguintes variáveis de observação para cada vulnerabilidade detectada:

`- ID_Aplicacao: Identificador único do projeto analisado`  
`- Plataforma_Geradora: Ferramenta IA utilizada (ex: Vercel v0, Bolt.new)`  
`- Complexidade_Prompt: Nível de abstração (Baixo/Médio/Alto)`  
`- Categoria_OWASP: Qual falha do Top 10 ocorreu (ex: A03:2021-Injection)`  
`- Codigo_CWE: Identificador padrão da fraqueza (ex: CWE-89)`  
`- Severidade: Baixa, Média, Alta ou Crítica`  
`- Trecho_Vulneravel: Snippet do código contendo a falha`  
