import streamlit as st 

# Configurando da pagina 
st.set_page_config(
    page_title = "Projeto de Estirização Streamlit",
    page_icon="",
    layout = "wide"
)

#Titulo e subtitulo 
st.title("Projeto de eEstilizaçao Strinit ")
st.subheader("Exemlo de como organizar e estinizar um app")

#Barra lateral 
st.sidebar.header("Filtros")
st.sidebar.checkbox("Ativar tema escuro", key="tema")
st.sidebar.slider("Selecionar valor", 0, 100, 25)

#Metricas
st.metric("Vendas", "R$ 50.000","+5")
st.metric("Usuarios", "1.200", "-2%")

#colunas
col1, col2, col3, = st.columns(3) 

with col1:
    st.header("Coluna 1")
    st.success("Tudocerto!" )
    st.button("Clique aqui")
    
with col2:
    st.header("Coluna 2")
    st.warning("Atenção!")
    st.radio("Escolha um item", ["Item a", "Item b", "Item c"])
    
with col3:
    st.header("Coluna 3")
    st.info("Informação util")
    st.selectbox("escolha um item", ["Item 1", "Item 2", "Item 3"])
    
#Expander

    with st.expander("Clique para ver mais detalhes:"):
        st.write("Aqui dentro voce pode colocar informaçoes, graficas ou tabelas")
        st.checkbox("Ativar detalhe extra")
        st.text_input("Digite algo interessante")
    
#Cores e Markdown
st.markdown(
    """
    <div style = 'background-color: #f9f9f9; padding; 10px; border-radius: 10px'>
    <h4 style='color: #FF5733: '> Texto colorido com personalizado</h4>
    </div>
    """,
    unsafe_allow_html=True
)
    
#Rodape
st.markdown("---")
st.markdown("Exemplo simples de stelização mo streamlit sem logica completa")