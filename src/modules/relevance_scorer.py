# Relevance Scorer - Sistema de cálculo de relevância

class RelevanceScorer:
    """
    Módulo responsável por calcular relevância entre trends e perfis
    """
    
    def __init__(self, llm_client, database):
        self.llm_client = llm_client
        self.database = database
    
    def calculate_relevance(self, trend_item, user_profile):
        """
        Calcula score de relevância (0-100) entre trend e perfil
        
        Args:
            trend_item: dict com dados da tendência
            user_profile: dict com dados do perfil
        
        Returns:
            dict: Score e justificativa
        """
        pass
    
    def build_relevance_prompt(self, trend, profile):
        """Constrói prompt para cálculo de relevância"""
        pass
    
    def extract_score_from_response(self, llm_response):
        """Extrai score numérico da resposta do LLM"""
        pass
    
    def extract_justification_from_response(self, llm_response):
        """Extrai justificativa da resposta do LLM"""
        pass
    
    def cache_relevance_score(self, relevance_data):
        """Salva score de relevância no cache"""
        pass
    
    def get_cached_relevance(self, trend_id, profile_id):
        """Recupera score de relevância do cache"""
        pass
    
    def batch_calculate_relevance(self, trends, user_profile):
        """Calcula relevância para múltiplas trends de uma vez"""
        pass 