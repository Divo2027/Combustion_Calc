# -*- coding: utf-8 -*-
import io
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Yokogawa | Efici\u00eancia de Combust\u00e3o",
    page_icon="\U0001f525",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1rem;
            padding-bottom: 1.5rem;
            padding-left: 2rem;
            padding-right: 2rem;
        }
        h1 {
            margin-top: 0px !important;
            margin-bottom: 2px !important;
            font-size: 22px !important;
            font-weight: 700 !important;
            color: #003366 !important;
        }
        hr {
            margin: 6px 0px !important;
            border-color: #cbd5e1 !important;
        }
        div[data-testid="stMetric"] {
            background-color: #f8fafc;
            border: 1px solid #e2e8f0;
            border-left: 4px solid #004F9E;
            padding: 6px 10px;
            border-radius: 6px;
        }
        div[data-testid="stMetricLabel"] {
            font-size: 10px !important;
            font-weight: 600 !important;
            color: #64748b !important;
            text-transform: uppercase;
        }
        div[data-testid="stMetricValue"] {
            font-size: 16px !important;
            font-weight: 700 !important;
            color: #0f172a !important;
        }
        .sub-titulo-diag {
            font-size: 11px !important;
            font-weight: 700;
            color: #003366;
            margin-bottom: 4px;
            display: block;
            text-transform: uppercase;
            letter-spacing: 0.4px;
        }
        .stElementContainer {
            margin-bottom: 4px !important;
        }
        .stDownloadButton button {
            width: 100%;
            padding: 4px 10px;
            font-size: 12px;
            font-weight: 600;
            height: 36px;
            border-radius: 6px;
            border: 1px solid #004F9E;
        }
    </style>
""",
    unsafe_allow_html=True,
)

try:
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
except NameError:
    diretorio_atual = os.getcwd()

caminho_logo = None
for nome_arquivo in (
    "logo.jpg",
    "logo.png",
    "logo.jpeg",
    "yokogawa.png",
    "yokogawa.jpg",
    "LOGO.JPG",
    "LOGO.PNG",
):
    teste = os.path.join(diretorio_atual, nome_arquivo)
    if os.path.exists(teste):
        caminho_logo = teste
        break

c_topo1, c_topo2 = st.columns([4.2, 1.4])

with c_topo1:
    st.title(
        "\U0001f525 Calculadora de Efici\u00eancia de Combust\u00e3o"
    )
    st.markdown(
        "<p style='margin:0; font-size:12px; color:#475569;'>Diagn\u00f3stico termodin\u00e2mico da chamin\u00e9, correla\u00e7\u00e3o CO x O\u2082 e impacto financeiro em tempo real.</p>",
        unsafe_allow_html=True,
    )

with c_topo2:
    if caminho_logo:
        st.image(caminho_logo, width=210)
    else:
        st.markdown(
            """
            <div style="display:flex; justify-content:flex-end; align-items:center;">
                <div style="background-color:#ffffff; border:1px solid #cbd5e1; border-bottom:4px solid #FFD100; border-radius:6px; padding:6px 16px; box-shadow:0 2px 4px rgba(0,0,0,0.06); text-align:center;">
                    <div style="font-family:'Arial Black', 'Helvetica Neue', Arial, sans-serif; font-size:21px; font-weight:900; color:#004F9E; letter-spacing:1.8px; line-height:1.05;">
                        YOKOGAWA
                    </div>
                    <div style="font-family:Arial, sans-serif; font-size:8.5px; font-weight:700; color:#475569; letter-spacing:0.6px; margin-top:2px;">
                        Co-innovating tomorrow\u2122
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")

st.sidebar.markdown(
    """
    <div style="background-color:#004F9E; padding:8px 12px; border-radius:6px; border-bottom:3px solid #FFD100; margin-bottom:12px; text-align:center;">
        <span style="font-family:'Arial Black', sans-serif; color:#ffffff; font-size:15px; font-weight:900; letter-spacing:1.5px;">YOKOGAWA</span><br>
        <span style="color:#e2e8f0; font-size:10px;">Analisadores de Gases & Combust\u00e3o</span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.header("\u2699\ufe0f Par\u00e2metros do Processo")
combustivel = st.sidebar.selectbox(
    "Combust\u00edvel:",
    [
        "G\u00e1s Natural",
        "\u00d3leo Combust\u00edvel",
        "Biomassa / Cavaco",
    ],
    key="sb_combustivel",
)

if combustivel == "G\u00e1s Natural":
    k_siegert, o2_min, o2_max = 0.38, 1.5, 3.0
elif combustivel == "\u00d3leo Combust\u00edvel":
    k_siegert, o2_min, o2_max = 0.48, 2.0, 4.0
else:
    k_siegert, o2_min, o2_max = 0.65, 4.5, 7.0

st.sidebar.info(
    f"**Meta O\u2082 ({combustivel}):** {o2_min}% a {o2_max}%  \n"
    f"**Fator de Siegert (k):** {k_siegert}"
)

st.sidebar.markdown("---")
st.sidebar.header("\U0001f4b0 Custos & Opera\u00e7\u00e3o")
consumo_horario = st.sidebar.number_input(
    "Consumo (kg/h ou m\u00b3/h)",
    min_value=1.0,
    value=1000.0,
    step=50.0,
    key="sb_consumo",
)
custo_combustivel = st.sidebar.number_input(
    "Custo Unit\u00e1rio (R$)",
    min_value=0.01,
    value=3.50,
    step=0.10,
    key="sb_custo",
)
horas_ano = st.sidebar.number_input(
    "Horas/ano de opera\u00e7\u00e3o",
    min_value=1,
    max_value=8760,
    value=7200,
    step=100,
    key="sb_horas",
)

i1, i2, i3, i4 = st.columns(4)
with i1:
    o2_medido = st.number_input(
        "O\u2082 Chamin\u00e9 (%)",
        min_value=0.0,
        max_value=20.9,
        value=5.0,
        step=0.1,
        key="inp_o2",
    )
with i2:
    co_ppm = st.number_input(
        "CO Chamin\u00e9 (ppm)",
        min_value=0.0,
        max_value=50000.0,
        value=100.0,
        step=10.0,
        key="inp_co",
    )
with i3:
    t_chamine = st.number_input(
        "Temp. Chamin\u00e9 (\u00b0C)",
        min_value=0.0,
        max_value=1000.0,
        value=180.0,
        step=1.0,
        key="inp_tchamine",
    )
with i4:
    t_ambiente = st.number_input(
        "Temp. Ambiente (\u00b0C)",
        min_value=-10.0,
        max_value=60.0,
        value=25.0,
        step=1.0,
        key="inp_tambiente",
    )

co_percent = co_ppm / 10000.0
o2_corrigido = o2_medido - (co_percent / 2.0)
delta_t = t_chamine - t_ambiente

st.markdown("---")
if o2_medido >= 21.0 or o2_corrigido >= 21.0 or o2_corrigido < 0:
    st.error(
        "\u26a0\ufe0f Valores de O\u2082 e CO fisicamente imposs\u00edveis."
    )
elif delta_t <= 0:
    st.error(
        "\u26a0\ufe0f A temperatura da chamin\u00e9 deve ser maior que a ambiente."
    )
else:
    excesso_ar = (o2_corrigido / (21.0 - o2_corrigido)) * 100.0
    perda_chamine = k_siegert * (delta_t / (21.0 - o2_medido))
    eficiencia_atual = max(0.0, 100.0 - perda_chamine)

    if perda_chamine < 10 and co_ppm <= 200:
        cor_fumaca, status_fumaca, cor_borda, opacidade_fumaca = (
            "#f8fafc",
            "Otimizado (Queima Limpa)",
            "#22c55e",
            "0.75",
        )
    elif perda_chamine < 18 and co_ppm <= 500:
        cor_fumaca, status_fumaca, cor_borda, opacidade_fumaca = (
            "#94a3b8",
            "Alerta (Excesso Perda / CO)",
            "#f59e0b",
            "0.85",
        )
    else:
        cor_fumaca, status_fumaca, cor_borda, opacidade_fumaca = (
            "#334155",
            "Cr\u00edtico (Alta Perda / Fuma\u00e7a Densa)",
            "#ef4444",
            "0.95",
        )

    o2_ideal = (o2_min + o2_max) / 2.0
    perda_ideal = k_siegert * (delta_t / (21.0 - o2_ideal))
    eficiencia_ideal = max(0.1, 100.0 - perda_ideal)

    faixa_o2_sim = np.linspace(0.5, 15.0, 120)
    lista_eficiencia_sim = [
        max(0.0, 100.0 - (k_siegert * (delta_t / (21.0 - x))))
        for x in faixa_o2_sim
    ]

    lista_co_sim = []
    for x in faixa_o2_sim:
        if x < o2_min:
            co_simulado = 100.0 + (5000.0 * (np.exp(o2_min - x) - 1.0))
            lista_co_sim.append(min(co_simulado, 10000.0))
        else:
            lista_co_sim.append(max(100.0 - (x * 5.0), 10.0))

    painel_esquerdo, painel_direito = st.columns(2)
    with painel_esquerdo:
        st.markdown(
            "<span class='sub-titulo-diag'>\U0001f4ca Diagn\u00f3stico T\u00e9cnico Atual</span>",
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns(3)
        c1.metric("Excesso de Ar", f"{excesso_ar:.1f}%")
        c2.metric("Perda Chamin\u00e9", f"{perda_chamine:.1f}%")
        c3.metric("Efici\u00eancia T\u00e9rmica", f"{eficiencia_atual:.1f}%")

    with painel_direito:
        st.markdown(
            "<span class='sub-titulo-diag'>\U0001f4b0 Impacto Econ\u00f4mico Anual</span>",
            unsafe_allow_html=True,
        )
        custo_anual = consumo_horario * custo_combustivel * horas_ano
        f1, f2 = st.columns(2)
        f1.metric("Custo Anual Combust\u00edvel", f"R$ {custo_anual:,.0f}")

        economia_anual = 0.0
        if eficiencia_atual < eficiencia_ideal:
            perc_econ = 1.0 - (eficiencia_atual / eficiencia_ideal)
            economia_anual = custo_anual * perc_econ
            f2.metric(
                "Economia Potencial",
                f"R$ {economia_anual:,.0f}",
                delta=f"-{perc_econ*100:.1f}% de gasto",
                delta_color="normal",
            )
        else:
            f2.metric("Economia Potencial", "R$ 0", delta="Opera\u00e7\u00e3o \u00d3tima")

    st.markdown("---")

    col_grafico, col_lateral_dir = st.columns([2.4, 1.1])

    with col_grafico:
        st.markdown(
            "<span class='sub-titulo-diag'>\U0001f4c8 Correla\u00e7\u00e3o Operacional: CO x O\u2082 e Ponto de Otimiza\u00e7\u00e3o</span>",
            unsafe_allow_html=True,
        )

        fig, ax1 = plt.subplots(figsize=(8.5, 3.5), dpi=140)
        fig.patch.set_facecolor("#ffffff")
        ax1.set_facecolor("#f8fafc")
        plt.rcParams.update({"font.size": 8.0})

        cor_eficiencia = "#16a34a"
        ax1.set_xlabel(
            "Concentra\u00e7\u00e3o de O\u2082 na Chamin\u00e9 (%)",
            fontweight="bold",
            color="#334155",
            labelpad=5,
        )
        ax1.set_ylabel(
            "Efici\u00eancia T\u00e9rmica (%)",
            color=cor_eficiencia,
            fontweight="bold",
        )
        linha1 = ax1.plot(
            faixa_o2_sim,
            lista_eficiencia_sim,
            color=cor_eficiencia,
            linewidth=2.2,
            label="Efici\u00eancia T\u00e9rmica (%)",
        )
        ax1.fill_between(
            faixa_o2_sim,
            lista_eficiencia_sim,
            min(lista_eficiencia_sim),
            color=cor_eficiencia,
            alpha=0.08,
        )
        ax1.tick_params(axis="y", labelcolor=cor_eficiencia)
        ax1.grid(True, linestyle="--", alpha=0.45, color="#cbd5e1")

        ponto_ef = ax1.plot(
            o2_medido,
            eficiencia_atual,
            marker="o",
            markersize=8,
            color="#0f172a",
            markerfacecolor="#facc15",
            markeredgewidth=1.8,
            zorder=5,
            label=f"Sua Efici\u00eancia ({eficiencia_atual:.1f}%)",
        )

        ponto_otimo = ax1.plot(
            o2_ideal,
            eficiencia_ideal,
            marker="*",
            markersize=12,
            color="#0f172a",
            markerfacecolor="#004F9E",
            markeredgewidth=1.2,
            zorder=6,
            label=f"Ponto Otimizado ({o2_ideal:.1f}% O\u2082 | {eficiencia_ideal:.1f}%)",
        )
        ax1.axvline(
            x=o2_ideal,
            color="#004F9E",
            linestyle=":",
            linewidth=1.2,
            alpha=0.75,
        )

        ax2 = ax1.twinx()
        cor_co = "#dc2626"
        ax2.set_ylabel(
            "Mon\u00f3xido de Carbono - CO (ppm)",
            color=cor_co,
            fontweight="bold",
        )
        linha2 = ax2.plot(
            faixa_o2_sim,
            lista_co_sim,
            color=cor_co,
            linewidth=1.8,
            linestyle="--",
            label="Curva CO x O\u2082 (ppm)",
        )
        ax2.tick_params(axis="y", labelcolor=cor_co)

        ponto_co = ax2.plot(
            o2_medido,
            co_ppm,
            marker="X",
            markersize=8,
            color="#0f172a",
            markerfacecolor="#fb923c",
            markeredgewidth=1.5,
            zorder=5,
            label=f"Seu CO ({co_ppm:.0f} ppm)",
        )

        zona_ideal = ax1.axvspan(
            o2_min,
            o2_max,
            color="#eab308",
            alpha=0.16,
            label=f"Zona Ideal O\u2082 ({o2_min}\u2013{o2_max}%)",
        )

        linhas_totais = (
            linha1 + ponto_ef + ponto_otimo + linha2 + ponto_co + [zona_ideal]
        )
        labels_totais = [l.get_label() for l in linhas_totais]
        ax1.legend(
            linhas_totais,
            labels_totais,
            loc="lower left",
            frameon=True,
            facecolor="white",
            edgecolor="#cbd5e1",
            framealpha=0.94,
            fontsize=7.3,
        )

        fig.tight_layout(pad=0.9)
        st.pyplot(fig)
        plt.close(fig)

    with col_lateral_dir:
        st.markdown(
            "<span class='sub-titulo-diag'>\U0001f3ed Monitor Visual da Chamin\u00e9</span>",
            unsafe_allow_html=True,
        )

        svg_chamine = f"""
        <div style="background: linear-gradient(180deg, #003366 0%, #0f172a 100%); border-radius: 8px; padding: 10px 12px; border-left: 5px solid {cor_borda}; margin-bottom: 10px;">
            <div style="display: flex; align-items: center; justify-content: space-between;">
                <svg width="95" height="95" viewBox="0 0 120 120">
                    <circle cx="52" cy="34" r="11" fill="{cor_fumaca}" opacity="{opacidade_fumaca}" />
                    <circle cx="66" cy="24" r="14" fill="{cor_fumaca}" opacity="{opacidade_fumaca}" />
                    <circle cx="84" cy="17" r="16" fill="{cor_fumaca}" opacity="{opacidade_fumaca}" />
                    <circle cx="102" cy="14" r="13" fill="{cor_fumaca}" opacity="0.55" />
                    <polygon points="37,62 63,62 64,70 36,70" fill="#FFD100" />
                    <polygon points="35,80 65,80 66,88 34,88" fill="#FFD100" />
                    <rect x="24" y="112" width="52" height="6" rx="2" fill="#334155" />
                </svg>
                <div style="flex: 1; padding-left: 10px;">
                    <div style="color: #FFD100; font-size: 10px; text-transform: uppercase; font-weight: 700;">Status Flue Gas</div>
                    <div style="color: #ffffff; font-size: 13px; font-weight: 700; margin-top: 2px;">{status_fumaca}</div>
                    <div style="color: #cbd5e1; font-size: 11px; margin-top: 6px;">
                        Temp: <b>{t_chamine:.0f} \u00b0C</b> | CO: <b>{co_ppm:.0f} ppm</b>
                    </div>
                </div>
            </div>
        </div>
        """
        st.markdown(svg_chamine, unsafe_allow_html=True)

        st.markdown(
            "<span class='sub-titulo-diag'>\U0001f4c1 Central de Relat\u00f3rios Yokogawa</span>",
            unsafe_allow_html=True,
        )

        linhas_relatorio = [
            "==================================================",
            "YOKOGAWA - RELATORIO TECNICO DE COMBUSTAO",
            "==================================================",
            f"Combustivel Analisado: {combustivel}",
            f"- O2 Medido: {o2_medido:.1f} % (Ponto Otimo: {o2_ideal:.1f} %)",
            f"- CO Medido: {co_ppm:.0f} ppm",
            f"- Temperatura da Chamine: {t_chamine:.1f} C",
            f"- Temperatura Ambiente: {t_ambiente:.1f} C",
            f"- Excesso de Ar Calculado: {excesso_ar:.1f} %",
            f"- Perda na Chamine: {perda_chamine:.2f} %",
            f"- Eficiencia Termica Atual: {eficiencia_atual:.2f} %",
            f"- Eficiencia Alvo Otimizada: {eficiencia_ideal:.2f} %",
            f"- Status da Queima: {status_fumaca}",
            f"- Custo Anual Estimado: R$ {custo_anual:,.2f}",
            f"- Economia Anual Potencial: R$ {economia_anual:,.2f}",
            "==================================================",
                    ]
        relatorio_texto = "\n".join(linhas_relatorio)

        df_excel = pd.DataFrame(
            {
                "O2 na Chamine (%)": faixa_o2_sim,
                "Eficiencia Termica (%)": lista_eficiencia_sim,
                "CO Simulado (ppm)": lista_co_sim,
            }
        )

        st.download_button(
            "\U0001f4c4 Gerar Relat\u00f3rio T\u00e9cnico (.txt)",
            data=relatorio_texto,
            file_name="yokogawa_relatorio_combustao.txt",
            mime="text/plain",
            key="btn_relatorio_txt",
        )

        try:
            buffer_excel = io.BytesIO()
            with pd.ExcelWriter(buffer_excel, engine="openpyxl") as writer:
                df_excel.to_excel(
                    writer, index=False, sheet_name="Yokogawa_Combustao"
                )
            st.download_button(
                "\U0001f4be Exportar Curva CO x O\u2082 (.xlsx)",
                data=buffer_excel.getvalue(),
                file_name="yokogawa_simulacao_eficiencia.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                key="btn_excel_xlsx",
            )
        except ImportError:
            csv_data = df_excel.to_csv(index=False).encode("utf-8")
            st.download_button(
                "\U0001f4be Exportar Curva CO x O\u2082 (.csv)",
                data=csv_data,
                file_name="yokogawa_simulacao_eficiencia.csv",
                mime="text/csv",
                key="btn_excel_csv",
            )

    
