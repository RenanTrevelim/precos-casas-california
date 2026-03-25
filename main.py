import streamlit as st
from src.predict import predict
import pandas as pd

st.set_page_config(
    page_title="Previsão de Preços de Casas da Califórnia",
    layout="centered"
)

st.title("Previsão de Preços de Casas da Califórnia (Upload CSV)")

st.write("Faça o upload de um arquivo CSV com os dados para a previsão")

# Upload do arquivo
arquivo = st.file_uploader("Coloque o arquivo CSV aqui", type=["csv"])

if arquivo is not None:
    try:
        # Ler CSV
        df = pd.read_csv(arquivo)

        st.subheader("📄 Dados carregados:")
        st.dataframe(df)

        # Botão para prever
        if st.button("Prever"):

            # Fazer previsão
            previsoes = predict(df)

            # Adicionar ao Dataframe
            df["previsao_casa"] = previsoes

            st.subheader("📊 Resultado das previsões:")
            st.dataframe(df)

            # Botão para download
            csv_resultado = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇️ Baixar resultados",
                data=csv_resultado,
                file_name="previsoes_valor_casas.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"Erro ao processar o arquivo: {e}")