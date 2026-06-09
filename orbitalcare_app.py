import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px

# Configuração da página
st.set_page_config(
    page_title="OrbitalCare - Telemedicina via Satélite",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilo customizado
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .header-title {
        color: #1A3621;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .subheader {
        color: #4A6B82;
        font-size: 1.2em;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Título e descrição
st.markdown('<div class="header-title">🛰️ OrbitalCare</div>', unsafe_allow_html=True)
st.markdown('<div class="subheader">Plataforma de Telemedicina via Satélite + IA</div>', unsafe_allow_html=True)
st.markdown("---")

# Menu lateral
with st.sidebar:
    st.image("https://via.placeholder.com/300x100?text=OrbitalCare+Logo", use_column_width=True)
    st.markdown("### Menu de Navegação")
    page = st.radio("Selecione uma seção:", [
        "Dashboard",
        "Coleta de Dados",
        "Análise de IA",
        "Teleconsulta",
        "Estatísticas"
    ])

# ============================================
# PÁGINA 1: DASHBOARD
# ============================================
if page == "Dashboard":
    st.markdown("### 📊 Dashboard de Monitoramento")
    st.markdown("Visualização em tempo real da rede OrbitalCare")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Pacientes Conectados",
            value="2,847",
            delta="+12 hoje",
            delta_color="normal"
        )
    
    with col2:
        st.metric(
            label="Diagnósticos Realizados",
            value="1,523",
            delta="+89 hoje",
            delta_color="normal"
        )
    
    with col3:
        st.metric(
            label="Satélites Ativos",
            value="156",
            delta="100% cobertura",
            delta_color="normal"
        )
    
    with col4:
        st.metric(
            label="Taxa de Sucesso",
            value="94.2%",
            delta="+2.1%",
            delta_color="normal"
        )
    
    st.markdown("---")
    
    # Gráfico de pacientes por região
    st.markdown("### 📍 Pacientes por Região")
    
    regions_data = {
        'Região': ['Amazônia', 'Marítimo', 'Nordeste', 'Centro-Oeste', 'Sul'],
        'Pacientes': [850, 620, 540, 480, 357],
        'Diagnósticos': [720, 580, 420, 350, 273]
    }
    df_regions = pd.DataFrame(regions_data)
    
    fig_regions = go.Figure(data=[
        go.Bar(name='Pacientes', x=df_regions['Região'], y=df_regions['Pacientes'], marker_color='#D95C41'),
        go.Bar(name='Diagnósticos', x=df_regions['Região'], y=df_regions['Diagnósticos'], marker_color='#4A6B82')
    ])
    fig_regions.update_layout(barmode='group', height=400, hovermode='x unified')
    st.plotly_chart(fig_regions, use_container_width=True)
    
    st.markdown("---")
    
    # Gráfico de tempo de resposta
    st.markdown("### ⏱️ Tempo Médio de Resposta (minutos)")
    
    dates = pd.date_range(start='2026-05-01', end='2026-06-09', freq='D')
    response_times = np.random.normal(loc=8, scale=2, size=len(dates))
    response_times = np.clip(response_times, 2, 20)
    
    df_response = pd.DataFrame({
        'Data': dates,
        'Tempo (min)': response_times
    })
    
    fig_response = go.Figure()
    fig_response.add_trace(go.Scatter(
        x=df_response['Data'],
        y=df_response['Tempo (min)'],
        mode='lines+markers',
        name='Tempo de Resposta',
        line=dict(color='#D95C41', width=3),
        marker=dict(size=6)
    ))
    fig_response.update_layout(height=400, hovermode='x unified')
    st.plotly_chart(fig_response, use_container_width=True)

# ============================================
# PÁGINA 2: COLETA DE DADOS
# ============================================
elif page == "Coleta de Dados":
    st.markdown("### 📱 Formulário de Coleta de Dados do Paciente")
    st.markdown("Simule a coleta de sinais vitais em campo")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Informações do Paciente")
        patient_id = st.text_input("ID do Paciente", value="PAC-2026-001")
        patient_name = st.text_input("Nome do Paciente", value="João Silva")
        patient_age = st.number_input("Idade", min_value=1, max_value=120, value=45)
        patient_location = st.selectbox("Localização", [
            "Comunidade Ribeirinha - Amazonas",
            "Navio Mercante - Atlântico",
            "Zona Rural - Nordeste",
            "Área de Desastre - Sul"
        ])
    
    with col2:
        st.subheader("Sinais Vitais (Coletados via Sensores IoT)")
        heart_rate = st.slider("Frequência Cardíaca (bpm)", min_value=40, max_value=150, value=78)
        blood_pressure_sys = st.slider("Pressão Arterial (Sistólica)", min_value=80, max_value=200, value=120)
        blood_pressure_dia = st.slider("Pressão Arterial (Diastólica)", min_value=40, max_value=120, value=80)
        oxygen_saturation = st.slider("Saturação de Oxigênio (%)", min_value=70, max_value=100, value=97)
        temperature = st.slider("Temperatura Corporal (°C)", min_value=35.0, max_value=42.0, value=36.8, step=0.1)
    
    st.markdown("---")
    
    # Sintomas
    st.subheader("Sintomas Relatados")
    symptoms = st.multiselect(
        "Selecione os sintomas",
        ["Febre", "Tosse", "Dor de Cabeça", "Dificuldade Respiratória", "Dor no Peito", "Fadiga", "Nenhum"],
        default=["Febre", "Tosse"]
    )
    
    st.markdown("---")
    
    # Botão para enviar dados
    if st.button("📡 Enviar Dados via Satélite", key="send_data"):
        st.success("✅ Dados transmitidos com sucesso via satélite Starlink!")
        st.info(f"Paciente: {patient_name} | ID: {patient_id} | Localização: {patient_location}")
        st.info(f"Dados enviados em: {datetime.now().strftime('%H:%M:%S')}")

# ============================================
# PÁGINA 3: ANÁLISE DE IA
# ============================================
elif page == "Análise de IA":
    st.markdown("### 🤖 Análise Assistida por IA")
    st.markdown("Processamento de dados e diagnóstico preliminar")
    
    # Simulação de análise
    st.markdown("#### Dados do Paciente Recebidos")
    
    patient_data = {
        "Frequência Cardíaca": "78 bpm",
        "Pressão Arterial": "120/80 mmHg",
        "Saturação de Oxigênio": "97%",
        "Temperatura": "36.8°C",
        "Sintomas": "Febre, Tosse"
    }
    
    for key, value in patient_data.items():
        st.write(f"**{key}:** {value}")
    
    st.markdown("---")
    
    # Análise de IA
    st.markdown("#### 🔍 Análise da IA em Tempo Real")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Possíveis Diagnósticos:**")
        diagnoses = pd.DataFrame({
            'Diagnóstico': ['Pneumonia', 'Bronquite', 'Gripe', 'Resfriado'],
            'Probabilidade': [85, 65, 45, 30],
            'Confiança': ['Muito Alta', 'Alta', 'Média', 'Baixa']
        })
        
        fig_diagnoses = go.Figure(data=[
            go.Bar(
                x=diagnoses['Probabilidade'],
                y=diagnoses['Diagnóstico'],
                orientation='h',
                marker=dict(color='#D95C41')
            )
        ])
        fig_diagnoses.update_layout(height=300, showlegend=False)
        st.plotly_chart(fig_diagnoses, use_container_width=True)
    
    with col2:
        st.markdown("**Recomendações:**")
        st.warning("⚠️ **Risco Elevado Detectado**")
        st.info("""
        - Encaminhar para teleconsulta com pneumologista
        - Monitorar saturação de oxigênio a cada 2 horas
        - Prescrever antibiótico de amplo espectro
        - Realizar radiografia de tórax se possível
        """)
    
    st.markdown("---")
    
    # Score de risco
    st.markdown("#### 📊 Score de Risco Geral")
    
    risk_score = 78
    
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=risk_score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Score de Risco (0-100)"},
        delta={'reference': 50},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#D95C41"},
            'steps': [
                {'range': [0, 30], 'color': "#90EE90"},
                {'range': [30, 70], 'color': "#FFD700"},
                {'range': [70, 100], 'color': "#FF6B6B"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    fig_gauge.update_layout(height=400)
    st.plotly_chart(fig_gauge, use_container_width=True)

# ============================================
# PÁGINA 4: TELECONSULTA
# ============================================
elif page == "Teleconsulta":
    st.markdown("### 👨‍⚕️ Interface de Teleconsulta")
    st.markdown("Conectar paciente com especialista via satélite")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("#### 📹 Vídeo da Teleconsulta")
        st.info("🎥 Simulação: Vídeo em tempo real via satélite Starlink (Latência: ~30ms)")
        st.image("https://via.placeholder.com/600x400?text=Video+Teleconsulta", use_column_width=True)
    
    with col2:
        st.markdown("#### 📋 Informações da Consulta")
        st.write("**Especialista:** Dr. Carlos Mendes")
        st.write("**Especialidade:** Pneumologia")
        st.write("**Status:** 🟢 Online")
        st.write("**Latência:** 28ms")
        st.write("**Qualidade:** HD 1080p")
        
        if st.button("📞 Iniciar Chamada", key="start_call"):
            st.success("✅ Chamada iniciada com sucesso!")
    
    st.markdown("---")
    
    st.markdown("#### 💬 Chat de Comunicação")
    
    chat_messages = [
        ("Especialista", "Boa tarde, como está se sentindo?"),
        ("Paciente", "Com febre e tosse há 3 dias"),
        ("Especialista", "Vou analisar seus exames. Pode respirar fundo para mim?"),
        ("Paciente", "Pronto, respirei fundo"),
        ("Especialista", "Pelos sintomas e dados, vou prescrever um antibiótico. Você tem acesso a farmácia?"),
    ]
    
    for sender, message in chat_messages:
        if sender == "Especialista":
            st.write(f"**{sender}:** {message}")
        else:
            st.write(f"{sender}: {message}")

# ============================================
# PÁGINA 5: ESTATÍSTICAS
# ============================================
elif page == "Estatísticas":
    st.markdown("### 📈 Estatísticas e Relatórios")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Taxa de Diagnósticos por Tipo")
        
        diagnosis_types = pd.DataFrame({
            'Tipo': ['Infecções Respiratórias', 'Hipertensão', 'Diabetes', 'Traumas', 'Outros'],
            'Quantidade': [450, 320, 280, 210, 263]
        })
        
        fig_pie = px.pie(
            diagnosis_types,
            values='Quantidade',
            names='Tipo',
            color_discrete_sequence=['#D95C41', '#4A6B82', '#1A3621', '#FFD700', '#90EE90']
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.markdown("#### Satisfação dos Pacientes")
        
        satisfaction_data = pd.DataFrame({
            'Mês': ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun'],
            'Satisfação (%)': [88, 89, 91, 92, 93, 94]
        })
        
        fig_satisfaction = go.Figure()
        fig_satisfaction.add_trace(go.Scatter(
            x=satisfaction_data['Mês'],
            y=satisfaction_data['Satisfação (%)'],
            mode='lines+markers',
            name='Satisfação',
            line=dict(color='#4A6B82', width=3),
            marker=dict(size=10)
        ))
        fig_satisfaction.update_layout(height=400, yaxis_range=[80, 100])
        st.plotly_chart(fig_satisfaction, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("#### 🌍 Cobertura Global")
    
    coverage_data = pd.DataFrame({
        'Continente': ['América do Sul', 'África', 'Ásia', 'Europa', 'Oceania'],
        'Cobertura (%)': [92, 78, 85, 88, 75],
        'Pacientes': [2847, 1520, 3210, 1890, 450]
    })
    
    fig_coverage = go.Figure()
    fig_coverage.add_trace(go.Bar(
        x=coverage_data['Continente'],
        y=coverage_data['Cobertura (%)'],
        name='Cobertura (%)',
        marker_color='#D95C41'
    ))
    fig_coverage.update_layout(height=400)
    st.plotly_chart(fig_coverage, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #4A6B82; font-size: 0.9em;">
    OrbitalCare © 2026 | FIAP Global Solution | Saúde Sem Fronteiras
    </div>
""", unsafe_allow_html=True)
