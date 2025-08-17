# Database Models - Modelos de dados

from dataclasses import dataclass
from typing import Dict, List, Optional
from datetime import datetime

@dataclass
class Profile:
    """Modelo para dados de perfil"""
    id: str
    linkedin_url: Optional[str]
    manual_text: Optional[str]
    persona_json: str
    expertise_json: str
    pillars_json: str
    tone_voice_json: str
    created_at: datetime
    updated_at: datetime

@dataclass
class Trend:
    """Modelo para dados de tendência"""
    id: str
    title: str
    summary: Optional[str]
    source: str
    url: Optional[str]
    timestamp: datetime
    processed_at: datetime

@dataclass
class RelevanceScore:
    """Modelo para scores de relevância"""
    id: int
    profile_id: str
    trend_id: str
    score: int
    justification: str
    calculated_at: datetime

@dataclass
class GeneratedContent:
    """Modelo para conteúdo gerado"""
    id: str
    profile_id: str
    content_type: str  # 'post', 'article', 'reply'
    content_text: str
    metadata_json: str
    created_at: datetime 