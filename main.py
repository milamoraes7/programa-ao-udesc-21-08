import streamlit as st
import pandas as pd
from datetime import datetime
from io import BytesIO

st.set_page_config(page_title="Planilha de Estudos", layout="wide")

st.title("📚 Planilha de Estudos Interativa")

# Inicializa dados na sessão
if "planilha" not in st.session_state:
    st.session_state.planilha = pd.DataFrame(columns=["Data", "Matéria", "Tópico", "Tempo Estudado (h)", "Status"])

# Formulário para adicionar estudo
with st.form("Adicionar Estudo"):
    data = st.date_input("📅 Data do Estudo", datetime.today())
    materia = st.text_input("📘 Matéria")
    topico = st.text_input("📝 Tópico/Assunto")
    tempo = st.number_input("⏳ Tempo de estudo (h)", min_value=0.0, step=0.5)
    status = st.selectbox("✅ Status", ["Pendente", "Em andamento", "Concluído"])

    adicionar = st.form_submit_button("Adicionar")

    if adicionar:
        novo = pd.DataFrame([[data, materia, topico, tempo, status]],
                            columns=["Data", "Matéria", "Tópico", "Tempo Estudado (h)", "Status"])
        st.session_state.planilha = pd.concat([st.session_state.planilha, novo], ignore_index=True)
        st.success("Estudo adicionado com sucesso!")

# Mostrar planilha
st.subheader("📊 Sua Planilha de Estudos")
st.dataframe(st.session_state.planilha, use_container_width=True)

# Estatísticas
if not st.session_state.planilha.empty:
    st.subheader("📈 Resumo")
    total_horas = st.session_state.planilha["Tempo Estudado (h)"].sum()
    concluidos = (st.session_state.planilha["Status"] == "Concluído").sum()

    col1, col2 = st.columns(2)
    col1.metric("⏰ Total de Horas", f"{total_horas:.1f} h")
    col2.metric("📕 Tópicos Concluídos", concluidos)

    # Gráfico
    graf = st.session_state.planilha.groupby("Matéria")["Tempo Estudado (h)"].sum().reset_index()
    st.bar_chart(graf.set_index("Matéria"))


# --- Exportar para Excel ---
def to_excel(df):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Estudos")
    return output.getvalue()


st.download_button(
    label="📥 Exportar Planilha em Excel",
    data=to_excel(st.session_state.planilha),
    file_name="planilha_estudos.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
