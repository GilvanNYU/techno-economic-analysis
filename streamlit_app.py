import streamlit as st
import pandas as pd
from io import StringIO


def main():
    st.set_page_config(page_title="Simple Data Plotter", layout="wide")
    st.title("Simple Data Plotter")

    st.markdown(
        """
        Envie um arquivo CSV contendo colunas numéricas e a aplicação irá plotar automaticamente.
        Você também pode gerar um conjunto de exemplo clicando em 'Use example data'.
        """
    )

    col1, col2 = st.columns([3, 1])

    with col1:
        uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
        raw_text = st.text_area("Ou cole o CSV aqui", height=120)

    with col2:
        st.sidebar.header("Opções de visualização")
        chart_type = st.sidebar.selectbox("Tipo de gráfico", ["line", "area", "bar"])
        use_example = st.sidebar.button("Use example data")

    df = None

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
        except Exception as e:
            st.error(f"Erro ao ler CSV: {e}")
    elif raw_text and raw_text.strip():
        try:
            df = pd.read_csv(StringIO(raw_text))
        except Exception as e:
            st.error(f"Erro ao ler CSV do texto: {e}")
    elif use_example:
        import numpy as np

        x = pd.date_range("2020-01-01", periods=100)
        df = pd.DataFrame({
            "x": x,
            "series_a": (np.sin(np.linspace(0, 10, 100)) + np.random.rand(100) * 0.1),
            "series_b": (np.cos(np.linspace(0, 10, 100)) + np.random.rand(100) * 0.1),
        })
        df.set_index("x", inplace=True)

    if df is None:
        st.info("Envie um CSV, cole os dados ou clique em 'Use example data' para ver uma demo.")
        return

    st.subheader("Preview dos dados")
    st.dataframe(df.head())

    numeric_df = df.select_dtypes(include=["number"]) if not df.empty else pd.DataFrame()
    if numeric_df.empty:
        st.warning("Não foram encontradas colunas numéricas para plotar.")
        return

    st.subheader("Gráfico")
    if chart_type == "line":
        st.line_chart(numeric_df)
    elif chart_type == "area":
        st.area_chart(numeric_df)
    elif chart_type == "bar":
        st.bar_chart(numeric_df)


if __name__ == "__main__":
    main()
