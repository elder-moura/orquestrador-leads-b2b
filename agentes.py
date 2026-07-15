from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from busca_tool import pesquisar_empresa_web

# 1. Definimos a estrutura rígida do Relatório de Inteligência de Mercado
class RelatorioB2B(BaseModel):
    visao_geral: str = Field(
        description="Resumo do setor, tamanho aproximado e o que a empresa faz atualmente."
    )
    noticias_relevantes: str = Field(
        description="Principais fatos recentes e notícias coletadas sobre a empresa."
    )
    oportunidade_comercial: str = Field(
        description="Como nossa empresa pode ajudar ou vender para ela com base no cenário atual."
    )
    estrategia_abordagem: str = Field(
        description="Um roteiro de abordagem personalizado para o nosso time comercial enviar ao decisor."
    )

# Inicializamos o modelo (usando o confiável Llama 3.3)
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)

# Forçamos a saída estruturada para o Agente Analista
analista_estruturado = llm.with_structured_output(RelatorioB2B)

def rodar_inteligencia_b2b(nome_empresa: str) -> RelatorioB2B:
    # --- ETAPA 1: O AGENTE PESQUISADOR ENTRA EM AÇÃO ---
    print(f"\n🕵️‍♂️ [Agente Pesquisador] Iniciando levantamento sobre {nome_empresa}...")
    
    # Inicializa a variável com uma string vazia para evitar o erro de referência
    briefing_pesquisa = ""
    
    try:
        dados_brutos_internet = pesquisar_empresa_web(nome_empresa)
        
        # Se a busca falhou ou retornou erro, avisamos o agente para usar conhecimento interno
        if "Erro" in dados_brutos_internet or "Nenhuma informação" in dados_brutos_internet:
            briefing_pesquisa = "[Alerta: A busca em tempo real falhou ou retornou vazia. Use seu conhecimento interno.]"
        else:
            prompt_pesquisador = f"""
            Você é um Analista de Inteligência Competitiva Sênior. 
            Seu papel é analisar os dados brutos da internet fornecidos abaixo e filtrar apenas o que for de valor estratégico
            para negócios (lançamentos de produtos, mudanças de diretoria, novos mercados, desafios enfrentados).
            Elimine propagandas, termos genéricos e ruídos irrelevantes.
            
            DADOS BRUTOS DA WEB:
            {dados_brutos_internet}
            
            Resuma as principais descobertas sobre a {nome_empresa}:
            """
            print("🧠 [Agente Pesquisador] Filtrando notícias e gerando briefing estratégico...")
            briefing_pesquisa = llm.invoke(prompt_pesquisador).content
            
    except Exception as e:
        print(f"⚠️ [Sistema] Falha na etapa de pesquisa: {str(e)}. Usando modo de contingência.")
        briefing_pesquisa = f"[Alerta: Erro de conexão ao buscar dados na internet ({str(e)}). Use seu conhecimento interno.]"
    
    # --- ETAPA 2: O AGENTE ANALISTA ENTRA EM AÇÃO ---
    print(f"✍️ [Agente Analista] Elaborando relatório comercial estruturado...")
    
    prompt_analista = f"""
    Você é um Engenheiro de Vendas B2B e Analista de Mercado Sênior. 
    Sua missão é elaborar um relatório comercial estratégico completo sobre a {nome_empresa}.
    
    Abaixo está o briefing de pesquisa recente coletado na web sobre ela:
    ---
    {briefing_pesquisa}
    ---
    
    REGRA CRÍTICA DE SOBREVIVÊNCIA DO AGENTE:
    Se o briefing acima estiver vazio, contiver alertas de falha ou disser que não foram encontradas notícias, 
    NÃO desista e não dê desculpas. Use o seu vasto conhecimento prévio sobre a {nome_empresa} 
    ou sobre o setor de atuação dela para gerar um relatório brilhante e altamente estimativo. 
    Seja proativo!
    """
    
    relatorio_final = analista_estruturado.invoke(prompt_analista)
    return relatorio_final


    # --- ETAPA 1: O AGENTE PESQUISADOR ENTRA EM AÇÃO ---
    print(f"\n🕵️‍♂️ [Agente Pesquisador] Iniciando levantamento sobre {nome_empresa}...")
    dados_brutos_internet = pesquisar_empresa_web(nome_empresa)
    
    # Prompt do Agente Pesquisador para refinar os dados brutos
    prompt_analista = f"""
    Você é um Engenheiro de Vendas B2B e Analista de Mercado Sênior. 
    Sua missão é elaborar um relatório comercial estratégico completo sobre a {nome_empresa}.
    
    Abaixo está o briefing de pesquisa recente coletado na web sobre ela:
    ---
    {briefing_pesquisa}
    ---
    
    REGRA CRÍTICA DE SOBREVIVÊNCIA DO AGENTE:
    Se o briefing acima estiver vazio, confuso ou disser que não foram encontradas notícias, 
    NÃO desista e não dê desculpas. Use o seu próprio conhecimento prévio (como uma LLM atualizada) 
    sobre a {nome_empresa} ou sobre o setor de atuação dela para gerar um relatório brilhante e altamente estimativo. 
    Seja proativo!
    """
    
    print("🧠 [Agente Pesquisador] Filtrando notícias e gerando briefing estratégico...")
    briefing_pesquisa = llm.invoke(prompt_pesquisador).content
    
    # --- ETAPA 2: O AGENTE ANALISTA ENTRA EM AÇÃO ---
    print(f"✍️ [Agente Analista] Elaborando relatório comercial estruturado...")
    
    prompt_analista = f"""
    Você é um Engenheiro de Vendas B2B e Analista de Mercado. 
    Com base no briefing de pesquisa fornecido pelo seu colega, elabore um relatório comercial 
    estratégico completo sobre a {nome_empresa}.
    
    BRIEFING DO PESQUISADOR:
    {briefing_pesquisa}
    """
    
    relatorio_final = analista_estruturado.invoke(prompt_analista)
    return relatorio_final

# --- TESTE DOS AGENTES TRABALHANDO EM DUPLA ---
if __name__ == "__main__":
    nome_alvo = "Tesla"
    relatorio = rodar_inteligencia_b2b(nome_alvo)
    
    print("\n=========================================")
    print(f"📊 RELATÓRIO DE INTELIGÊNCIA: {nome_alvo.upper()}")
    print("=========================================")
    print(f"\n🔍 VISÃO GERAL:\n{relatorio.visao_geral}")
    print(f"\n📰 NOTÍCIAS RELEVANTES:\n{relatorio.noticias_relevantes}")
    print(f"\n💡 OPORTUNIDADE DE NEGÓCIO:\n{relatorio.oportunidade_comercial}")
    print(f"\n🎯 ESTRATÉGIA DE ABORDAGEM:\n{relatorio.estrategia_abordagem}")