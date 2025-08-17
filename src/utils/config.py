# Configuration - Configurações do sistema

import os
from typing import Dict, Any

class Config:
    """
    Gerenciador de configurações do sistema
    """
    
    def __init__(self):
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """Carrega configurações do arquivo ou variáveis de ambiente"""
        return {
            "llm": {
                "provider": os.getenv("LLM_PROVIDER", "openai"),
                "model": os.getenv("LLM_MODEL", "gpt-4"),
                "temperature": float(os.getenv("LLM_TEMPERATURE", "0.7")),
                "max_tokens": int(os.getenv("LLM_MAX_TOKENS", "2000"))
            },
            "cache": {
                "profile_ttl": int(os.getenv("CACHE_PROFILE_TTL", "86400")),
                "trends_ttl": int(os.getenv("CACHE_TRENDS_TTL", "21600")),
                "relevance_ttl": int(os.getenv("CACHE_RELEVANCE_TTL", "3600"))
            },
            "content": {
                "max_post_length": int(os.getenv("MAX_POST_LENGTH", "1300")),
                "max_article_length": int(os.getenv("MAX_ARTICLE_LENGTH", "800")),
                "max_hashtags": int(os.getenv("MAX_HASHTAGS", "5"))
            },
            "trends": {
                "sources": ["google_news", "hacker_news"],
                "max_trends_per_source": int(os.getenv("MAX_TRENDS_PER_SOURCE", "20")),
                "relevance_threshold": int(os.getenv("RELEVANCE_THRESHOLD", "50"))
            },
            "database": {
                "path": os.getenv("DB_PATH", "content_agency.db")
            }
        }
    
    def get(self, key: str, default=None):
        """Obtém valor de configuração"""
        pass
    
    def set(self, key: str, value: Any):
        """Define valor de configuração"""
        pass
    
    def save_config(self):
        """Salva configurações em arquivo"""
        pass 