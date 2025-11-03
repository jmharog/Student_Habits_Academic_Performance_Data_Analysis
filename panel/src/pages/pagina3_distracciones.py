import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.config import COLORS
from .pagina1_vision import apply_filters

def render(df):
    st.title("📱 Hábitos Negativos y Distracciones")
    st.markdown("### Análisis del impacto de las distracciones en el rendimiento")
    
    # Aplicar filtros
    df_filtered = apply_filters(df)
    
    # Mostrar información de filtrado
    st.info(f"📊 Mostrando **{len(df_filtered):,}** de **{len(df):,}** estudiantes ({len(df_filtered)/len(df)*100:.1f}%)")
    
    st.warning("""
    **📱 Horas de Distracciones = Redes Sociales + Netflix**
    
    Este indicador suma el tiempo dedicado a actividades de entretenimiento digital.
    """)
    
    # ================================================================
    # GRÁFICA 1: DISTRACCIONES TOTALES vs RENDIMIENTO
    # ================================================================
    st.subheader("1️⃣ Distracciones Totales vs Rendimiento Académico")
    
    fig1 = px.scatter(
        df_filtered,
        x='distraction_hours',
        y='exam_score',
        color='exam_score',
        color_continuous_scale='RdYlGn_r',  # Invertido: más distracción = rojo
        labels={
            'distraction_hours': 'Horas de Distracciones por Día',
            'exam_score': 'Nota del Examen'
        },
        trendline='ols',
        trendline_color_override='red'
    )
    
    corr_distraction = df_filtered['distraction_hours'].corr(df_filtered['exam_score'])
    
    fig1.update_layout(
        title=f"Relación entre Distracciones y Notas (Correlación: {corr_distraction:.3f})",
        height=450
    )
    
    st.plotly_chart(fig1, use_container_width=True)
    
    st.error(f"""
    **⚠️ Correlación:** {corr_distraction:.3f} - {'Relación NEGATIVA: Más distracciones se asocian con peores notas' if corr_distraction < 0 else 'Sin impacto negativo significativo'}
    """)
    
    # Métricas de componentes
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("📱 Redes Sociales (media)", f"{df_filtered['social_media_hours'].mean():.2f}h/día")
    
    with col2:
        netflix_hours = df_filtered['distraction_hours'] - df_filtered['social_media_hours']
        st.metric("📺 Netflix (media)", f"{netflix_hours.mean():.2f}h/día")
    
    with col3:
        st.metric("⏱️ Total Distracciones", f"{df_filtered['distraction_hours'].mean():.2f}h/día")
    
    # ================================================================
    # GRÁFICA 2: NIVELES DE DISTRACCIÓN Y RENDIMIENTO
    # ================================================================
    st.markdown("---")
    st.subheader("2️⃣ Rendimiento por Nivel de Distracción")
    
    # Categorizar niveles de distracción
    df_filtered['nivel_distraccion'] = pd.cut(
        df_filtered['distraction_hours'],
        bins=[0, 2, 4, 20],
        labels=['Bajo (0-2h)', 'Medio (2-4h)', 'Alto (4h+)']
    )
    
    # Calcular promedios por nivel
    avg_by_level = df_filtered.groupby('nivel_distraccion', observed=True).agg({
        'exam_score': 'mean',
        'student_id': 'count'
    }).reset_index()
    avg_by_level.columns = ['Nivel de Distracción', 'Nota Promedio', 'Cantidad de Estudiantes']
    
    fig3 = go.Figure()
    
    # Barras de nota promedio
    fig3.add_trace(go.Bar(
        x=avg_by_level['Nivel de Distracción'],
        y=avg_by_level['Nota Promedio'],
        name='Nota Promedio',
        marker_color=[COLORS['success'], COLORS['warning'], COLORS['danger']],
        text=avg_by_level['Nota Promedio'].round(1),
        textposition='outside'
    ))
    
    fig3.update_layout(
        title="Nota Promedio según Nivel de Distracción",
        yaxis_title="Nota Promedio",
        height=400,
        showlegend=False
    )
    
    st.plotly_chart(fig3, use_container_width=True)
    
    # Mostrar cantidad de estudiantes por nivel
    col1, col2, col3 = st.columns(3)
    
    for idx, row in avg_by_level.iterrows():
        with [col1, col2, col3][idx]:
            st.metric(
                row['Nivel de Distracción'],
                f"{row['Nota Promedio']:.1f} pts",
                f"{int(row['Cantidad de Estudiantes'])} estudiantes"
            )
    
    st.warning("""
    **💡 Recomendación:** Limitar las horas de distracciones (redes sociales + Netflix) a menos de 2 horas 
    diarias puede ayudar a mejorar significativamente el rendimiento académico.
    """)
