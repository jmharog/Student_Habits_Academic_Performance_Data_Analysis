import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.config import COLORS
from .pagina1_vision import apply_filters

def render(df):
    st.title("🎯 Conclusiones Finales")
    st.markdown("### Resumen ejecutivo del análisis de rendimiento estudiantil")
    
    # Aplicar filtros
    df_filtered = apply_filters(df)
    
    # Mostrar información de filtrado
    st.info(f"📊 Mostrando **{len(df_filtered):,}** de **{len(df):,}** estudiantes ({len(df_filtered)/len(df)*100:.1f}%)")
    
    # ================================================================
    # GRÁFICA 1: RESUMEN DE CORRELACIONES
    # ================================================================
    st.subheader("1️⃣ Resumen de Factores Analizados")
    
    # Calcular correlaciones
    corr_study = df_filtered['study_hours_per_day'].corr(df_filtered['exam_score'])
    corr_mental = df_filtered['mental_health_rating'].corr(df_filtered['exam_score'])
    corr_physical = df_filtered['physical_health_score'].corr(df_filtered['exam_score'])
    corr_distraction = df_filtered['distraction_hours'].corr(df_filtered['exam_score'])
    
    # Crear DataFrame de resumen
    summary_data = pd.DataFrame({
        'Factor': [
            '📚 Horas de Estudio',
            '🧠 Salud Mental',
            '🏥 Salud Física',
            '📱 Distracciones'
        ],
        'Correlación': [corr_study, corr_mental, corr_physical, corr_distraction]
    })
    
    # Ordenar por correlación absoluta
    summary_data['Correlación_Abs'] = summary_data['Correlación'].abs()
    summary_data = summary_data.sort_values('Correlación_Abs', ascending=True)
    
    fig1 = go.Figure(go.Bar(
        x=summary_data['Correlación'],
        y=summary_data['Factor'],
        orientation='h',
        marker=dict(
            color=summary_data['Correlación'],
            colorscale='RdYlGn',
            cmid=0,
            showscale=True,
            colorbar=dict(title="Correlación")
        ),
        text=summary_data['Correlación'].round(3),
        textposition='outside'
    ))
    
    fig1.update_layout(
        title="Impacto de Cada Factor en el Rendimiento Académico",
        xaxis_title="Correlación con exam_score",
        yaxis_title="",
        height=400
    )
    
    fig1.add_vline(x=0, line_dash="dash", line_color="gray")
    
    st.plotly_chart(fig1, use_container_width=True)
    
    st.success(f"""
    **🏆 Factor más importante:** Horas de Estudio (correlación: {corr_study:.3f})
    
    El tiempo dedicado al estudio es el **factor determinante** del rendimiento académico.
    """)
    
    # ================================================================
    # GRÁFICA 2: HORAS PROMEDIO PARA APROBAR Y SOBRESALIENTE
    # ================================================================
    st.markdown("---")
    st.subheader("2️⃣ Horas de Estudio Promedio según Nivel de Rendimiento")
    
    # Filtrar estudiantes que aprueban (>= 50)
    df_aprobados = df_filtered[df_filtered['exam_score'] >= 50]
    # Filtrar estudiantes con sobresaliente (>= 90)
    df_sobresaliente = df_filtered[df_filtered['exam_score'] >= 90]
    
    # Calcular promedio de horas de estudio
    if len(df_aprobados) > 0:
        avg_hours_pass = df_aprobados['study_hours_per_day'].mean()
    else:
        avg_hours_pass = 0
    
    if len(df_sobresaliente) > 0:
        avg_hours_excellent = df_sobresaliente['study_hours_per_day'].mean()
    else:
        avg_hours_excellent = 0
    
    # Calcular promedio general
    avg_hours_all = df_filtered['study_hours_per_day'].mean()
    
    # Crear gráfico de barras solo con promedios
    hours_data = pd.DataFrame({
        'Categoría': ['Promedio General', 'Promedio Aprobar\n(≥50)', 'Promedio Sobresaliente\n(≥90)'],
        'Horas': [avg_hours_all, avg_hours_pass, avg_hours_excellent],
        'Color': [COLORS['info'], COLORS['success'], COLORS['primary']]
    })
    
    fig2 = go.Figure(go.Bar(
        x=hours_data['Categoría'],
        y=hours_data['Horas'],
        marker_color=hours_data['Color'],
        text=hours_data['Horas'].round(2),
        textposition='outside'
    ))
    
    fig2.update_layout(
        title="Horas de Estudio Promedio por Día según Nivel de Rendimiento",
        yaxis_title="Horas de Estudio por Día",
        height=400,
        showlegend=False
    )
    
    st.plotly_chart(fig2, use_container_width=True)
    
    # Métricas clave
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            "📊 Promedio General",
            f"{avg_hours_all:.2f}h/día",
            f"{len(df_filtered)} estudiantes"
        )
    
    with col2:
        st.metric(
            "✅ Aprobar (≥50)",
            f"{avg_hours_pass:.2f}h/día",
            f"{len(df_aprobados)} estudiantes"
        )
    
    with col3:
        st.metric(
            "🌟 Sobresaliente (≥90)",
            f"{avg_hours_excellent:.2f}h/día",
            f"{len(df_sobresaliente)} estudiantes"
        )
    
    st.info(f"""
    **📊 Interpretación:**
    
    - Los estudiantes que **aprueban** (nota ≥ 50) estudian en promedio **{avg_hours_pass:.2f} horas/día**
    - Los estudiantes con **sobresaliente** (nota ≥ 90) estudian en promedio **{avg_hours_excellent:.2f} horas/día**
    - **Diferencia:** Para alcanzar un sobresaliente se requieren aproximadamente **{(avg_hours_excellent - avg_hours_pass):.2f} horas adicionales** por día
    
    Estos promedios muestran claramente la relación directa entre tiempo de estudio y rendimiento académico.
    """)
    
    # ================================================================
    # CONCLUSIONES FINALES
    # ================================================================
    st.markdown("---")
    
    # Calcular estadísticas
    total_students = len(df_filtered)
    passed = len(df_aprobados)
    excellent = len(df_sobresaliente)
    mean_score = df_filtered['exam_score'].mean()
    
    st.success(f"""
    ### 🎯 CONCLUSIONES FINALES DEL ANÁLISIS
    
    **1. Factor Determinante: HORAS DE ESTUDIO** 📚
    - Correlación: **{corr_study:.3f}** (la más alta)
    - El tiempo dedicado al estudio es el predictor MÁS importante del éxito académico
    - Promedio para aprobar: **{avg_hours_pass:.2f}h/día**
    - Promedio para sobresaliente: **{avg_hours_excellent:.2f}h/día**
    
    **2. Salud Integral** 🏥
    - Salud Mental: {corr_mental:.3f}
    - Salud Física: {corr_physical:.3f}
    - {'La salud mental tiene mayor impacto' if corr_mental > corr_physical else 'La salud física tiene mayor impacto' if corr_physical > corr_mental else 'Ambos factores tienen impacto similar'}
    
    **3. Impacto de Distracciones** 📱
    - Correlación: {corr_distraction:.3f} (NEGATIVA)
    - Las distracciones (redes sociales + Netflix) reducen el rendimiento
    - Promedio de distracciones: {df_filtered['distraction_hours'].mean():.2f}h/día
    
    **4. Tasa de Éxito**
    - **{passed/total_students*100:.1f}%** de estudiantes aprueban (≥50)
    - **{excellent/total_students*100:.1f}%** logran sobresaliente (≥90)
    - Nota promedio general: **{mean_score:.2f}**
    """)