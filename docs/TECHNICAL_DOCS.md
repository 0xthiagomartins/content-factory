# 📋 Documentação Técnica - Content Agency (LinkedIn Factory)

## 📋 Visão Geral Técnica

A Content Agency é uma arquitetura multi-agente baseada em Python que utiliza LangChain para orquestrar diferentes módulos especializados na geração de conteúdo contextualizado para LinkedIn.

### Arquitetura de Alto Nível

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Streamlit UI  │◄──►│  Core Engine    │◄──►│   SQLite DB     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                    ┌─────────┼─────────┐
                    │         │         │
            ┌───────▼────┐ ┌──▼──┐ ┌───▼──────┐
            │Profile     │ │Trend│ │Content   │
            │Synth       │ │Coll.│ │Generators│
            └────────────┘ └─────┘ └──────────┘
```

---

## 🏗️ Arquitetura dos Módulos

### 1. Profile Synth (Sintetizador de Perfil)

**Propósito**: Analisa perfis do LinkedIn e extrai informações estruturadas para personalização de conteúdo.

**Entrada**:
- URL do perfil LinkedIn (público)
- Texto manual (colagem de seções "Sobre" e "Experiência")

**Processamento**:
```
FUNCTION analyze_profile(input_data):
    IF input_data.type == "url":
        profile_text = scrape_linkedin_profile(input_data.url)
    ELSE:
        profile_text = input_data.manual_text
    
    prompt = build_profile_analysis_prompt(profile_text)
    llm_response = call_llm(prompt)
    
    structured_data = parse_json_response(llm_response)
    cache_profile_data(structured_data)
    
    RETURN structured_data
```

**Saída (JSON Schema)**:
```json
{
  "persona": {
    "name": "string",
    "title": "string",
    "industry": "string",
    "seniority_level": "string"
  },
  "expertise": {
    "primary_skills": ["string"],
    "secondary_skills": ["string"],
    "years_experience": "number"
  },
  "content_pillars": {
    "pillar_1": {
      "name": "string",
      "description": "string",
      "weight": "number (0-1)"
    }
  },
  "tone_voice": {
    "formality_level": "string (casual|professional|expert)",
    "personality_traits": ["string"],
    "writing_style": "string"
  }
}
```

### 2. Trends Collector (Coletor de Tendências)

**Propósito**: Coleta e processa tendências de múltiplas fontes para contextualizar conteúdo.

**Fontes de Dados**:
- Google News RSS (configurável por query)
- Hacker News API (top stories)
- Cache local com TTL de 6 horas

**Processamento**:
```
FUNCTION collect_trends():
    trends = []
    
    FOR EACH source IN configured_sources:
        raw_data = fetch_from_source(source)
        processed_items = deduplicate_and_clean(raw_data)
        
        FOR EACH item IN processed_items:
            summary = generate_summary(item.content)
            trend_item = {
                "title": item.title,
                "summary": summary,
                "source": source.name,
                "url": item.url,
                "timestamp": item.published_at,
                "relevance_score": null  // Calculado posteriormente
            }
            trends.append(trend_item)
    
    cache_trends(trends, ttl=6_hours)
    RETURN trends

FUNCTION deduplicate_and_clean(raw_data):
    // Remove duplicatas baseado em similaridade semântica
    // Limpa HTML e formatação
    // Extrai metadados essenciais
```

**Estrutura de Dados**:
```json
{
  "trend_id": "uuid",
  "title": "string",
  "summary": "string (max 200 chars)",
  "source": "google_news|hacker_news",
  "url": "string",
  "timestamp": "datetime",
  "relevance_score": "number (0-100)",
  "processed_at": "datetime"
}
```

### 3. Relevance Scorer (Sistema de Relevância)

**Propósito**: Calcula score de relevância (0-100) entre trends e perfil do usuário.

**Algoritmo de Scoring**:
```
FUNCTION calculate_relevance(trend_item, user_profile):
    prompt = build_relevance_prompt(trend_item, user_profile)
    llm_response = call_llm(prompt)
    
    // LLM retorna score 0-100 + justificativa
    score = extract_score_from_response(llm_response)
    justification = extract_justification_from_response(llm_response)
    
    relevance_data = {
        "trend_id": trend_item.id,
        "user_id": user_profile.id,
        "score": score,
        "justification": justification,
        "calculated_at": now()
    }
    
    cache_relevance_score(relevance_data)
    RETURN relevance_data

FUNCTION build_relevance_prompt(trend, profile):
    RETURN f"""
    Analise a relevância entre esta tendência e o perfil profissional:
    
    TENDÊNCIA: {trend.title}
    RESUMO: {trend.summary}
    
    PERFIL: {profile.persona.title}
    EXPERTISE: {profile.expertise.primary_skills}
    PILARES: {profile.content_pillars}
    
    Retorne apenas um JSON:
    {{"score": number(0-100), "justification": "string"}}
    """
```

**Critérios de Relevância**:
- Alinhamento com expertise primária (peso: 40%)
- Conexão com pilares de conteúdo (peso: 30%)
- Timing e atualidade (peso: 20%)
- Potencial de engajamento (peso: 10%)

### 4. Content Generators (Geradores de Conteúdo)

**Propósito**: Gera conteúdo específico baseado no tipo solicitado e contexto.

#### 4.1 Post Genérico
```
FUNCTION generate_generic_post(user_profile, pillar):
    prompt = f"""
    Gere um post do LinkedIn baseado no pilar: {pillar.name}
    
    CONTEXTO:
    - Perfil: {user_profile.persona.title}
    - Tom: {user_profile.tone_voice.formality_level}
    - Estilo: {user_profile.tone_voice.writing_style}
    
    REQUISITOS:
    - Máximo 1300 caracteres
    - Incluir call-to-action
    - Usar hashtags relevantes (máximo 5)
    - Estrutura: Hook + Valor + CTA
    """
    
    content = call_llm(prompt)
    RETURN format_linkedin_post(content)
```

#### 4.2 Post Baseado em Trend
```
FUNCTION generate_trend_post(trend_item, user_profile):
    prompt = f"""
    Gere um post contextualizando esta tendência para o perfil:
    
    TENDÊNCIA: {trend_item.title}
    RESUMO: {trend_item.summary}
    
    PERFIL: {user_profile.persona.title}
    EXPERTISE: {user_profile.expertise.primary_skills}
    
    REQUISITOS:
    - Contextualizar a tendência para a área do usuário
    - Adicionar insights práticos
    - Incluir referência à fonte original
    - Máximo 1300 caracteres
    """
    
    content = call_llm(prompt)
    RETURN format_linkedin_post(content)
```

#### 4.3 Artigo
```
FUNCTION generate_article(topic, user_profile, word_count=600):
    prompt = f"""
    Gere um artigo de {word_count} palavras sobre: {topic}
    
    PERFIL: {user_profile.persona.title}
    TOM: {user_profile.tone_voice.formality_level}
    
    ESTRUTURA:
    1. Introdução (hook + contexto)
    2. Desenvolvimento (2-3 pontos principais)
    3. Conclusão (insights + call-to-action)
    
    REQUISITOS:
    - Linguagem acessível mas profissional
    - Incluir exemplos práticos
    - Concluir com insights acionáveis
    """
    
    content = call_llm(prompt)
    RETURN format_article(content)
```

### 5. Suggestion Engine (Motor de Sugestões)

**Propósito**: Decide qual tipo de conteúdo gerar baseado em heurísticas e contexto.

**Algoritmo de Decisão**:
```
FUNCTION suggest_content_action(user_profile, top_trends):
    scores = []
    
    FOR EACH trend IN top_trends:
        relevance = trend.relevance_score
        
        IF relevance >= 80 AND has_active_conversation(trend):
            action = "reply"
            confidence = 0.9
        ELIF relevance >= 70 AND requires_depth(trend):
            action = "article"
            confidence = 0.8
        ELIF relevance >= 50:
            action = "trend_post"
            confidence = 0.7
        ELSE:
            action = "generic_post"
            confidence = 0.6
        
        scores.append({
            "trend": trend,
            "action": action,
            "confidence": confidence,
            "justification": generate_justification(trend, action)
        })
    
    // Ordena por confiança e retorna top 3
    RETURN sort_by_confidence(scores)[:3]

FUNCTION has_active_conversation(trend):
    // Verifica se há discussão ativa sobre o tema
    // Baseado em volume de menções e engajamento
    RETURN trend.social_volume > threshold

FUNCTION requires_depth(trend):
    // Verifica se o tema exige explicação detalhada
    complexity_keywords = ["guia", "tutorial", "análise", "estratégia"]
    RETURN any(keyword IN trend.title.lower() FOR keyword IN complexity_keywords)
```

---

## 💾 Modelo de Dados

### Schema do Banco SQLite

#### Tabela: profiles
```sql
CREATE TABLE profiles (
    id TEXT PRIMARY KEY,
    linkedin_url TEXT,
    manual_text TEXT,
    persona_json TEXT,
    expertise_json TEXT,
    pillars_json TEXT,
    tone_voice_json TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

#### Tabela: trends
```sql
CREATE TABLE trends (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    summary TEXT,
    source TEXT NOT NULL,
    url TEXT,
    timestamp TIMESTAMP,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Tabela: relevance_scores
```sql
CREATE TABLE relevance_scores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    profile_id TEXT,
    trend_id TEXT,
    score INTEGER,
    justification TEXT,
    calculated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (profile_id) REFERENCES profiles(id),
    FOREIGN KEY (trend_id) REFERENCES trends(id)
);
```

#### Tabela: generated_content
```sql
CREATE TABLE generated_content (
    id TEXT PRIMARY KEY,
    profile_id TEXT,
    content_type TEXT, -- 'post', 'article', 'reply'
    content_text TEXT,
    metadata_json TEXT, -- referências, hashtags, etc.
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (profile_id) REFERENCES profiles(id)
);
```

---

## 🔄 Fluxo de Processamento

### Fluxo Principal
```
1. Usuário insere perfil (URL ou texto)
   ↓
2. Profile Synth analisa e cacheia
   ↓
3. Trends Collector busca tendências atuais
   ↓
4. Relevance Scorer calcula scores para cada trend
   ↓
5. Suggestion Engine propõe 3 ações
   ↓
6. Usuário seleciona ação
   ↓
7. Content Generator cria conteúdo
   ↓
8. Conteúdo é salvo e exibido
```

### Fluxo de Cache
```
FUNCTION get_cached_profile(profile_id):
    cached = query_cache("profiles", profile_id)
    IF cached AND cached.age < 24_hours:
        RETURN cached.data
    ELSE:
        RETURN null

FUNCTION get_cached_trends():
    cached = query_cache("trends")
    IF cached AND cached.age < 6_hours:
        RETURN cached.data
    ELSE:
        RETURN collect_fresh_trends()
```

---

## 🎯 Prompts e Templates

### Template Base para Prompts
```
CONTEXT: {contexto_específico}

INSTRUCTIONS: {instruções_detalhadas}

CONSTRAINTS:
- {restrições_específicas}
- {formato_requerido}

OUTPUT_FORMAT: {formato_de_saída}

EXAMPLES: {exemplos_se_aplicável}
```

### Prompts Específicos

#### Profile Analysis Prompt
```
Analise este perfil do LinkedIn e extraia informações estruturadas:

{profile_text}

Retorne um JSON com:
- persona: informações básicas da pessoa
- expertise: habilidades e experiência
- content_pillars: 3-5 pilares de conteúdo sugeridos
- tone_voice: tom e estilo de escrita

Formato JSON obrigatório.
```

#### Relevance Scoring Prompt
```
Calcule a relevância (0-100) entre esta tendência e o perfil:

TENDÊNCIA: {trend_title}
{trend_summary}

PERFIL: {profile_info}

Considere:
- Alinhamento com expertise (40%)
- Conexão com pilares (30%)
- Timing/atualidade (20%)
- Potencial de engajamento (10%)

Retorne: {"score": number, "justification": "string"}
```

---

## ⚙️ Configurações e Parâmetros

### Configurações Globais
```json
{
  "llm": {
    "provider": "openai|ollama",
    "model": "gpt-4|llama2",
    "temperature": 0.7,
    "max_tokens": 2000
  },
  "cache": {
    "profile_ttl": 86400,  // 24 horas
    "trends_ttl": 21600,   // 6 horas
    "relevance_ttl": 3600  // 1 hora
  },
  "content": {
    "max_post_length": 1300,
    "max_article_length": 800,
    "max_hashtags": 5
  },
  "trends": {
    "sources": ["google_news", "hacker_news"],
    "max_trends_per_source": 20,
    "relevance_threshold": 50
  }
}
```

### Configurações por Usuário
```json
{
  "user_id": "string",
  "content_pillars": ["array"],
  "tone_preferences": "object",
  "trend_queries": ["array"],
  "posting_frequency": "daily|weekly",
  "excluded_topics": ["array"]
}
```

---

## 🔍 Métricas e Monitoramento

### Métricas Técnicas
- **Tempo de resposta**: < 30s para geração completa
- **Taxa de cache hit**: > 80% para perfis e trends
- **Precisão de relevância**: validada por usuários
- **Qualidade de conteúdo**: feedback qualitativo

### Métricas de Negócio
- **Posts gerados/semana**: meta ≥ 3
- **Engajamento médio**: tracking via LinkedIn
- **Leads originados**: DMs e conexões
- **Retenção de usuários**: uso contínuo

---

## 🛡️ Segurança e Privacidade

### Proteção de Dados
- **Cache local**: dados não saem do ambiente
- **Anonimização**: perfis não são identificáveis
- **TTL rigoroso**: dados expiram automaticamente
- **Sem persistência**: conteúdo gerado é opcional

### Limitações de API
- **Rate limiting**: respeita limites das APIs
- **Fallback manual**: funciona sem APIs externas
- **Cache inteligente**: minimiza chamadas desnecessárias

---

## 🔧 Manutenção e Operação

### Logs e Debugging
```
LOGGING_LEVELS:
- ERROR: Falhas críticas
- WARN: Problemas de performance
- INFO: Operações principais
- DEBUG: Detalhes de prompts e respostas
```

### Backup e Recuperação
- **SQLite**: backup automático diário
- **Configurações**: versionadas no Git
- **Prompts**: versionados e testados

### Monitoramento
- **Health checks**: status dos módulos
- **Performance**: tempo de resposta por operação
- **Erros**: tracking de falhas por tipo

---

*Documentação técnica v1.0 - Janeiro 2025* 