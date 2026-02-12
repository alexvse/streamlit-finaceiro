import streamlit as st
import pandas as pd

st.set_page_config(page_title="Finanças", page_icon="💸")
st.markdown(
    """

# Seja bem vindo!

## Espero que goste da nossa solução para controle financeiro!

"""
)

#Leitura dos dados
file_uploaded =  st.file_uploader(label="Entre com o arquivo csv",type=["csv"])


if file_uploaded:
 
 
    df = pd.read_csv(file_uploaded)
    df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y").dt.date

    #Exibição dos dados no app

    exp1 = st.expander("Dados Brutos")
    columns_fmt = {"Valor":st.column_config.NumberColumn("Valor", format="R$ %f")}
    exp1.dataframe(df, hide_index=True, column_config=columns_fmt)

    #Vizualisa dados das instituições
    exp2 = st.expander("Instituições")
    df_instituicao = df.pivot_table(index="Data", columns="Instituição", values="Valor")


    tab_data, tab_history, tab_share = exp2.tabs(["dados", "Historico", "Distribuiçã"])

    with tab_data:
        st.dataframe(df_instituicao)

    with tab_history:
         st.line_chart(df_instituicao)

    with tab_share:
        date = st.date_input("data para distribuição",
                            min_value=df_instituicao.index.min(),
                            max_value=df_instituicao.index.max())
        
        if date not in df_instituicao.index:
            st.warning("Entre com uma data valida!")

        #Exibe dados da ultima data
        else: 
            st.bar_chart(df_instituicao.loc[date])
            
