from duckduckgo_search import DDGS

def pesquisar_empresa_web(nome_empresa: str) -> str:
    """Busca notícias e informações recentes sobre uma empresa na internet usando a API mais recente."""
    print(f"\n🌐 [Tool] Buscando informações sobre '{nome_empresa}' no DuckDuckGo...")
    
    try:
        with DDGS() as ddgs:
            # query simplificada para garantir o retorno
            query = f"{nome_empresa} notícias negócios"
            
            # Usando a sintaxe atualizada da biblioteca
            resultados = list(ddgs.text(query, max_results=5))
            
        if not resultados:
            return f"Nenhuma informação encontrada para a empresa: {nome_empresa}"
            
        # Consolida os resultados em um bloco de texto para a LLM ler
        dados_brutos = []
        for r in resultados:
            # O dicionário moderno retorna 'title', 'href' e 'body'
            titulo = r.get('title', 'Sem título')
            link = r.get('href', 'Sem link')
            resumo = r.get('body', 'Sem resumo')
            dados_brutos.append(f"Título: {titulo}\nLink: {link}\nResumo: {resumo}\n---")
            
        return "\n".join(dados_brutos)
        
    except Exception as e:
        return f"Erro ao realizar a busca na internet: {str(e)}"

# --- TESTE RÁPIDO DA SUA TOOL ---
if __name__ == "__main__":
    resultado = pesquisar_empresa_web("BMW")
    print(resultado[:1500])  # Mostra as primeiras informpações coletadas