import streamlit as st
from eor_logic import avaliar_eor
import pandas as pd
import matplotlib.pyplot as plt
from report_generator import gerar_relatorio

# ---------------- CONFIGURAÇÃO DA PÁGINA ----------------
st.set_page_config(
    page_title="EOR Selection System",
    layout="centered"
)

st.title("Sistema de Seleção de Métodos EOR")

st.markdown("""
Este sistema auxilia na **seleção preliminar de reservatórios**
candidatos à aplicação de **Recuperação Avançada de Petróleo (EOR)**,
com base em critérios técnicos consagrados na literatura.
""")

# ---------------- FORMULÁRIO ----------------
st.header("Dados do Reservatório")

with st.form("reservoir_form"):
    profundidade = st.number_input("Profundidade do reservatório (m)", min_value=0.0)
    temperatura = st.number_input("Temperatura do reservatório (°C)", min_value=0.0)
    permeabilidade = st.number_input("Permeabilidade (mD)", min_value=0.0)
    porosidade = st.number_input("Porosidade (%)", min_value=0.0, max_value=100.0)
    viscosidade = st.number_input("Viscosidade do óleo (cP)", min_value=0.0)
    api = st.number_input("Grau API do óleo (°API)", min_value=0.0)
    so = st.number_input("Saturação de óleo (%)", min_value=0.0, max_value=100.0)
    rocha = st.selectbox("Tipo de rocha", ["Arenito", "Carbonato"])

    submitted = st.form_submit_button("Avaliar Métodos EOR")

# ---------------- AVALIAÇÃO ----------------
if submitted:
    st.session_state["dados_reservatorio"] = {
        "profundidade": profundidade,
        "temperatura": temperatura,
        "permeabilidade": permeabilidade,
        "porosidade": porosidade,
        "viscosidade": viscosidade,
        "api": api,
        "so": so,
        "rocha": rocha
    }

    st.session_state["resultados"] = avaliar_eor(
        st.session_state["dados_reservatorio"]
    )

# ---------------- RESULTADOS ----------------
if "resultados" in st.session_state:

    dados_reservatorio = st.session_state["dados_reservatorio"]
    resultados = sorted(
        st.session_state["resultados"],
        key=lambda x: x["score"],
        reverse=True
    )

    st.header("Resultados")

    if resultados:
        for r in resultados:
            st.subheader(r["metodo"])
            st.write(r["justificacao"])
            st.write(f"**Score técnico:** {r['score']}/5")
            st.divider()
    else:
        st.warning("Nenhum método EOR recomendado para as condições informadas.")

    # ---------------- TABELA ----------------
    if resultados:
        st.header("Resumo Comparativo")

        df = pd.DataFrame(resultados)
        df = df[["metodo", "score"]]
        st.table(df)

        # ---------------- GRÁFICO ----------------
        st.header("Comparação dos Métodos EOR")

        fig, ax = plt.subplots()
        ax.bar(df["metodo"], df["score"])
        ax.set_ylabel("Score Técnico")
        ax.set_xlabel("Métodos EOR")
        ax.set_title("Ranking Técnico dos Métodos EOR")
        plt.xticks(rotation=30)

        grafico_path = "grafico_eor.png"
        plt.tight_layout()
        plt.savefig(grafico_path)
        plt.close()

        st.pyplot(fig)

    # ---------------- PDF ----------------
    st.divider()
    st.header("Relatório Técnico")

    if st.button("Gerar Relatório em PDF"):
        pdf = gerar_relatorio(
            dados_reservatorio,
            resultados,
            grafico_path
        )

        with open(pdf, "rb") as file:
            st.download_button(
                label="📄 Download do Relatório PDF",
                data=file,
                file_name=pdf,
                mime="application/pdf"
            )
else:
    st.info("Preencha os dados do reservatório e avalie os métodos EOR para gerar resultados e relatório.")
