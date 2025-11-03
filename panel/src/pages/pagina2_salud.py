import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.config import COLORS
from .pagina1_vision import apply_filters

def render(df):
    st.title("🏥 Salud Mental y Física")
    st.markdown("### Análisis del impacto de la salud en el rendimiento académico")
    
    # Aplicar filtros
    df_filtered = apply_filters(df)
    
    # Mostrar información de filtrado
    st.info(f"📊 Mostrando **{len(df_filtered):,}** de **{len(df):,}** estudiantes ({len(df_filtered)/len(df)*100:.1f}%)")
    
    # ================================================================
    # GRÁFICA 1: SALUD MENTAL vs RENDIMIENTO
    # ================================================================
    st.subheader("1️⃣ Salud Mental vs Rendimiento Académico")
    
    fig1 = px.scatter(
        df_filtered,
        x='mental_health_rating',
        y='exam_score',
        color='exam_score',
        color_continuous_scale='Viridis',
        labels={
            'mental_health_rating': 'Puntuación de Salud Mental (0-10)',
            'exam_score': 'Nota del Examen'
        },
        trendline='ols',
        trendline_color_override='red'
    )
    
    corr_mental = df_filtered['mental_health_rating'].corr(df_filtered['exam_score'])
    
    fig1.update_layout(
        title=f"Relación entre Salud Mental y Notas (Correlación: {corr_mental:.3f})",
        height=450
    )
    
    st.plotly_chart(fig1, use_container_width=True)
    
    st.success(f"""
    **📌 Correlación:** {corr_mental:.3f} - {'Relación POSITIVA: Mejor salud mental se asocia con mejores notas' if corr_mental > 0 else 'Sin relación significativa'}
    """)
    
    # ================================================================
    # GRÁFICA 2: SALUD FÍSICA vs RENDIMIENTO
    # ================================================================
    st.markdown("---")
    st.subheader("2️⃣ Salud Física vs Rendimiento Académico")
    
    st.info("""
    **📋 Índice de Salud Física (0-100):**
    
    Este índice combina tres variables individuales del dataset:
    - 🛌 **Horas de sueño** (sleep_hours): ponderación 40%
    - 🏃 **Frecuencia de ejercicio** (exercise_frequency): ponderación 50%
    - 🥗 **Calidad de dieta** (diet_quality_num): ponderación 10%
    
    **💡 Ventaja:** La correlación del índice combinado es **mayor** que las correlaciones 
    individuales de sueño, ejercicio y dieta por separado. Al unir estas variables en un solo 
    indicador, obtenemos una medida más completa y precisa del impacto de la salud física.
    """)
    
    fig2 = px.scatter(
        df_filtered,
        x='physical_health_score',
        y='exam_score',
        color='exam_score',
        color_continuous_scale='Plasma',
        labels={
            'physical_health_score': 'Índice de Salud Física (0-100)',
            'exam_score': 'Nota del Examen'
        },
        trendline='ols',
        trendline_color_override='red'
    )
    
    corr_physical = df_filtered['physical_health_score'].corr(df_filtered['exam_score'])
    
    fig2.update_layout(
        title=f"Relación entre Salud Física y Notas (Correlación: {corr_physical:.3f})",
        height=450
    )
    
    st.plotly_chart(fig2, use_container_width=True)
    
    st.success(f"""
    **📌 Correlación:** {corr_physical:.3f} - {'Relación POSITIVA: Mejor salud física se asocia con mejores notas' if corr_physical > 0 else 'Sin relación significativa'}
    """)
    
    # ================================================================
    # GRÁFICA 3: COMPARACIÓN SALUD MENTAL vs FÍSICA
    # ================================================================
    st.markdown("---")
    st.subheader("3️⃣ Comparación: Salud Mental vs Salud Física")
    
    # Crear gráfico de barras comparativo
    comparison_data = pd.DataFrame({
        'Tipo de Salud': ['Salud Mental', 'Salud Física'],
        'Correlación con exam_score': [corr_mental, corr_physical],
        'Promedio': [
            df_filtered['mental_health_rating'].mean(),
            df_filtered['physical_health_score'].mean() / 10  # Normalizar a escala 0-10
        ]
    })
    
    fig3 = go.Figure()
    
    fig3.add_trace(go.Bar(
        name='Correlación',
        x=comparison_data['Tipo de Salud'],
        y=comparison_data['Correlación con exam_score'],
        marker_color=[COLORS['success'], COLORS['info']],
        text=comparison_data['Correlación con exam_score'].round(3),
        textposition='outside'
    ))
    
    fig3.update_layout(
        title="Comparación del Impacto de Salud Mental vs Física",
        yaxis_title="Correlación con Nota del Examen",
        height=400,
        showlegend=False
    )
    
    st.plotly_chart(fig3, use_container_width=True)
    
    # Métricas comparativas
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(
            "🧠 Salud Mental",
            f"{df_filtered['mental_health_rating'].mean():.2f}/10",
            f"Correlación: {corr_mental:.3f}"
        )
    
    with col2:
        st.metric(
            "🏥 Salud Física",
            f"{df_filtered['physical_health_score'].mean():.1f}/100",
            f"Correlación: {corr_physical:.3f}"
        )
    
    if corr_mental > corr_physical:
        st.warning("""
        **⚠️ Conclusión:** La **salud mental** tiene un mayor impacto en el rendimiento académico 
        que la salud física. Es importante priorizar el bienestar emocional y psicológico.
        """)
    else:
        st.warning("""
        **⚠️ Conclusión:** La **salud física** tiene un mayor impacto en el rendimiento académico 
        que la salud mental. Mantener buenos hábitos físicos (sueño, ejercicio, dieta) es clave.
        """)
