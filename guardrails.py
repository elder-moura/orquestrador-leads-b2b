import re

# Expressões regulares para detectar dados pessoais (PII) e credenciais
RE_CPF = r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|\b\d{11}\b"
RE_EMAIL = r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"
RE_CHAVE_API = r"\bgsk_[a-zA-Z0-9]{32,}\b"  # Padrão de chaves Groq

def validar_entrada(texto: str) -> tuple[bool, str]:
    """
    Analisa a entrada do usuário.
    Retorna (True, 'Ok') se for segura, ou (False, 'Motivo') se violar os guardrails.
    """
    # 1. Bloqueia tentativas de injeção de dados sensíveis (PII)
    if re.search(RE_CPF, texto):
        return False, "Detecção de dado sensível: CPF. Por razões de privacidade, não envie CPFs para o agente."
        
    if re.search(RE_EMAIL, texto):
        return False, "Detecção de dado sensível: E-mail. Por razões de segurança, não envie e-mails pessoais."
    
    # 2. Bloqueia buscas excessivamente longas que possam ser tentativas de Prompt Injection
    if len(texto) > 100:
        return False, "A busca excede o limite seguro de 100 caracteres para nomes de empresas."
        
    return True, "Entrada segura"

def aplicar_guardrail_saida(relatorio_pydantic) -> bool:
    """
    Varre todos os campos do relatório gerado pela IA para garantir que nenhuma
    chave de API ou credencial foi exposta acidentalmente.
    """
    campos_para_validar = [
        relatorio_pydantic.visao_geral,
        relatorio_pydantic.noticias_relevantes,
        relatorio_pydantic.oportunidade_comercial,
        relatorio_pydantic.estrategia_abordagem
    ]
    
    for campo in campos_para_validar:
        if re.search(RE_CHAVE_API, campo):
            return False  # Bloqueia pois detectou potencial vazamento de chave
            
    return True