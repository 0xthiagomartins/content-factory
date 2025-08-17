# 📄 Product Design Document (PDD)
**Projeto:** Content Agency — MVP (LinkedIn Factory)  
**Autor:** Thiago Martins  
**Data:** 2025-08-17

## 1) Visão Geral
Fábrica de conteúdo multi-agente com foco inicial no **LinkedIn** para captação de clientes.  
Funcionalidades-chave:
- **Síntese do perfil** (cache).
- Leitura de **trends** (Google News RSS + Hacker News) e **relevância** ao perfil.
- Criação de **post genérico**, **post baseado em trend** e **artigo**.
- **Sugestão de ação** (post / reply / artigo).
- UI em **Streamlit**. Backend em **Python + LangChain**. Persistência em **SQLite**.

## 2) Objetivos do MVP
- Baixo custo (opção de LLM local via Ollama).
- Operação manual (sem publicar/agendar).
- Produção consistente e contextualizada ao perfil.
- Cachear síntese e tendências para evitar recomputações desnecessárias.

## 3) Escopo Funcional
### Entrada
- URL do perfil (público) **ou** texto manual (Sobre/Experiências).
- Config: objetivos, pilares, tom, consultas de trends (queries).

### Processamento
- **Síntese de perfil** (LLM → JSON).
- **Coleta de trends** (RSS) + **ranking de relevância** (0–100, via LLM).
- **Geração de conteúdo**:
  - Post **genérico** (pilar).
  - Post **replicando trend** (contextualização + insights práticos).
  - **Artigo** curto (500–800 palavras).
- **Sugestão de ação**: heurística + LLM (post/reply/artigo) com justificativa.

### Saída
- Texto pronto para LinkedIn (post/artigo).
- Justificativa + referências (quando aplicável).
- Histórico salvo em SQLite.

## 4) Arquitetura (alto nível)
```mermaid
flowchart LR
  A[UI: Streamlit] --> B[Profile Synth]
  A --> C[Trends Collector]
  B --> D[Cache: SQLite]
  C --> D
  D --> E[Relevance Scorer]
  E --> D
  D --> F[Suggestion Engine]
  D --> G[Content Generators]
  F --> A
  G --> A
```

- **Profile Synth**: gera JSON com persona, expertise, pilares sugeridos e tom.  
- **Trends Collector**: RSS (Google News/HN) + deduplicação + resumo.  
- **Relevance Scorer**: LLM para nota 0–100 (perfil+pilares vs item).  
- **Suggestion Engine**: decide ação (post/reply/artigo).  
- **Content Generators**: prompts específicos para cada formato.

## 5) Decisão de Ação (lógica resumida)
```mermaid
flowchart TD
  S[Top 5 trends ranqueados] -->|relevância >= 70 e conversa ativa| R[Reply]
  S -->|tema exige profundidade/guia| A[Artigo]
  S -->|caso contrário| P[Post]
  R --> O[Saída: texto + refs]
  A --> O
  P --> O
```

Regras:
- **Reply**: quando houver oportunidade clara de discussão prática (relevância alta + tendência social).  
- **Artigo**: quando o tema exigir estrutura/guia.  
- **Post**: default para insights rápidos (evergreen ou micro-aprendizados).

## 6) Requisitos Não Funcionais
- Simplicidade de operação (Streamlit).
- Baixo custo (Ollama local opcional).
- Portabilidade (SQLite).
- Modularidade (agentes e prompts desacoplados).
- Extensível para novas fontes/plataformas.

## 7) MVP vs Futuro
**MVP**
- Síntese de perfil em cache.
- Trends (Google News/HN) + ranking.
- Geração: post genérico, trend-based, artigo.
- Sugestão de ação (JSON + justificativa).

**Futuro**
- Outras plataformas (X/IG/Medium).
- Agendamento/publicação (Playwright/Buffer).
- Métricas de engajamento e feedback loop.
- Fine-tuning de estilo com posts históricos.
- Multi-idioma (PT/EN/FR).

## 8) Riscos & Mitigações
- **Scraping bloqueado**: modo manual (colagem de perfil).
- **Conteúdo genérico**: manter e iterar **style guide** e pilares.
- **Trends pouco relevantes**: fallback para post genérico.
- **Custos de API**: preferir Ollama local; ligar pesquisa só quando necessário.

## 9) Métricas de Sucesso
- ≥ 3 posts/semana produzidos pelo fluxo.
- ↑ engajamento (likes/comments) vs baseline.
- Leads inbound/DM originados pelos conteúdos.
- Feedback qualitativo de clareza/autoridade.

## 10) Cronograma (MVP)
1. Infra/Repo/SQLite/Streamlit — ✅  
2. Síntese de perfil + cache — ✅  
3. Trends + relevância — ✅  
4. Geração de conteúdo — ✅  
5. Sugestão de ação — ✅  
6. Documentação — ✅
