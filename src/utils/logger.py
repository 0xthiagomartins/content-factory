# Logger - Sistema de logs

import logging
from typing import Optional

class Logger:
    """
    Sistema de logging para a aplicação
    """
    
    def __init__(self, name="content_agency", level=logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        self.setup_handler()
    
    def setup_handler(self):
        """Configura handler para logs"""
        pass
    
    def info(self, message: str):
        """Log de informação"""
        pass
    
    def warning(self, message: str):
        """Log de aviso"""
        pass
    
    def error(self, message: str):
        """Log de erro"""
        pass
    
    def debug(self, message: str):
        """Log de debug"""
        pass
    
    def log_llm_call(self, prompt: str, response: str, duration: float):
        """Log específico para chamadas LLM"""
        pass
    
    def log_performance(self, operation: str, duration: float):
        """Log de performance"""
        pass 