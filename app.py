import streamlit as st
from agentes import rodar_inteligencia_b2b
from guardrails import validar_entrada, aplicar_guardrail_saida

# Configuração do painel
st.set_page_config(page_title="Inteligência de Leads B2B", page_icon="💼", layout="centered")

st.title("💼 Orquestrador de Inteligência de Mercado B2B")
st.markdown("---")

# 1. Gerenciamento de Estado para Limpar a Tela
if "nome_empresa_input" not in st.session_state:
    st.session_state.nome_empresa_input = ""
if "relatorio_gerado" not in st.session_state:
    st.session_state.relatorio_gerado = None

# Função para limpar a pesquisa anterior
def limpar_pesquisa():
    st.session_state.nome_empresa_input = ""
    st.session_state.relatorio_gerado = None
    st.rerun()

st.markdown("""
    Digite o nome de uma empresa (cliente ou concorrente) para gerar um relatório de inteligência.
    *O sistema conta com criptografia fictícia de ponta e **Guardrails de Proteção de Dados (PII)***.
""")

# Campo de texto conectado ao Session State
nome_empresa = st.text_input(
    "Qual empresa você deseja analisar?", 
    value=st.session_state.nome_empresa_input,
    key="empresa_input_field",
    placeholder="Ex: Tesla, Nubank, BMW..."
)

# Atualiza o estado ao digitar
st.session_state.nome_empresa_input = nome_empresa

# Colunas para organizar os botões de ação na mesma linha
col1, col2 = st.columns([4, 1])

with col1:
    botao_buscar = st.button("🚀 Gerar Relatório de Inteligência", use_container_width=True)

with col2:
    # Botão de limpeza usando a função que criamos acima
    botao_limpar = st.button("🧹 Limpar", on_click=limpar_pesquisa, use_container_width=True)

# Processamento da busca
if botao_buscar:
    if not nome_empresa:
        st.warning("Por favor, digite o nome de uma empresa para iniciar.")
    else:
        # --- APLICANDO GUARDRAIL DE ENTRADA ---
        entrada_valida, motivo_bloqueio = validar_entrada(nome_empresa)
        
        if not entrada_valida:
            st.error(f"🛑 **Busca Bloqueada pelo Guardrail de Segurança:** {motivo_bloqueio}")
        else:
            with st.spinner(f"🕵️‍♂️ Agentes pesquisando e higienizando dados para '{nome_empresa}'..."):
                try:
                    relatorio = rodar_inteligencia_b2b(nome_empresa)
                    
                    # --- APLICANDO GUARDRAIL DE SAÍDA ---
                    if not aplicar_guardrail_saida(relatorio):
                        st.error("🛑 **Erro de Segurança:** A resposta da IA continha padrões de credenciais internas e foi bloqueada para sua proteção.")
                    else:
                        # Salva o relatório no estado para não sumir ao interagir com a tela
                        st.session_state.relatorio_gerado = relatorio
                        st.success("✅ Relatório gerado com sucesso!")
                        
                except Exception as e:
                    st.error(f"Ocorreu um erro ao processar o relatório: {str(e)}")

# Exibe o relatório caso ele exista no Session State
if st.session_state.relatorio_gerado:
    relatorio = st.session_state.relatorio_gerado
    st.markdown("---")
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "🔍 Visão Geral", 
        "📰 Notícias Relevantes", 
        "💡 Oportunidade Comercial", 
        "🎯 Estratégia de Abordagem"
    ])
    
    with tab1:
        st.subheader("Visão Geral do Lead")
        st.info(relatorio.visao_geral)
        
    with tab2:
        st.subheader("Fatos e Notícias Recentes")
        st.write(relatorio.noticias_relevantes)
        
    with tab3:
        st.subheader("Como podemos gerar valor")
        st.success(relatorio.oportunidade_comercial)
        
    with tab4:
        st.subheader("Sugestão de Script de Abordagem")
        st.code(relatorio.estrategia_abordagem, language="markdown")