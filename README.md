# 🎯 Content Agency - LinkedIn Factory

Fábrica de conteúdo multi-agente focada no LinkedIn para captação de clientes.

## 📋 Visão Geral

Sistema que utiliza IA para gerar conteúdo contextualizado para LinkedIn, combinando análise de perfil, coleta de tendências e geração inteligente de posts e artigos.

## 🚀 Instalação

### Pré-requisitos
- Python 3.9+
- OpenAI API Key (ou Ollama local)

### Setup
```bash
# Clone o repositório
git clone <repository-url>
cd content-factory

# Instale as dependências
pip install -r requirements.txt

# Configure as variáveis de ambiente
cp .env.example .env
# Edite o arquivo .env com suas configurações
```

### Configuração
Crie um arquivo `.env` com:
```env
# LLM Configuration
LLM_PROVIDER=openai
LLM_MODEL=gpt-4
OPENAI_API_KEY=your_api_key_here

# Cache Configuration
CACHE_PROFILE_TTL=86400
CACHE_TRENDS_TTL=21600
CACHE_RELEVANCE_TTL=3600

# Content Configuration
MAX_POST_LENGTH=1300
MAX_ARTICLE_LENGTH=800
MAX_HASHTAGS=5
```

## 🏃‍♂️ Execução

```bash
# Execute a aplicação Streamlit
streamlit run src/app.py
```

A aplicação estará disponível em `http://localhost:8501`

## 📁 Estrutura do Projeto

```
content-factory/
├── src/
│   ├── app.py                 # Aplicação principal Streamlit
│   ├── core/
│   │   └── engine.py          # Motor principal do sistema
│   ├── modules/
│   │   ├── profile_synth.py   # Análise de perfis
│   │   ├── trends_collector.py # Coleta de tendências
│   │   ├── relevance_scorer.py # Sistema de relevância
│   │   ├── content_generators.py # Geradores de conteúdo
│   │   └── suggestion_engine.py # Motor de sugestões
│   ├── database/
│   │   ├── connection.py      # Conexão SQLite
│   │   └── models.py          # Modelos de dados
│   ├── llm/
│   │   └── client.py          # Cliente LLM
│   └── utils/
│       ├── config.py          # Configurações
│       └── logger.py          # Sistema de logs
├── docs/
│   ├── PDD.md                 # Product Design Document
│   ├── ROADMAP.md             # Roadmap do projeto
│   └── TECHNICAL_DOCS.md      # Documentação técnica
├── requirements.txt           # Dependências
└── README.md                  # Este arquivo
```

## 🎯 Funcionalidades

### ✅ MVP (Concluído)
- **Análise de Perfil**: Extração de informações estruturadas do LinkedIn
- **Coleta de Trends**: Google News RSS + Hacker News
- **Sistema de Relevância**: Scoring 0-100 para trends
- **Geração de Conteúdo**: Posts, artigos e replies
- **Motor de Sugestões**: Recomendações inteligentes
- **Cache Inteligente**: Otimização de performance

### 🔄 Em Desenvolvimento
- Interface melhorada
- Analytics básicos
- Personalização avançada

## 🛠️ Tecnologias

- **Frontend**: Streamlit
- **Backend**: Python + LangChain
- **Database**: SQLite
- **LLM**: OpenAI GPT-4 / Ollama
- **APIs**: Google News RSS, Hacker News

## 📊 Métricas de Sucesso

- ≥ 3 posts/semana produzidos
- Tempo de geração < 5 minutos
- Relevância média > 70%
- ↑ 20% engajamento vs baseline

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Contato

Thiago Martins - [@seu_twitter](https://twitter.com/seu_twitter)

Link do projeto: [https://github.com/seu_usuario/content-factory](https://github.com/seu_usuario/content-factory) 