import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.config import COLORS

def apply_filters(df):
    """
    Función reutilizable para aplicar filtros comunes en todas las páginas.
    """
    st.sidebar.markdown("### 🔍 Filtros")
    
    # Filtro por género
    genders = ['Todos'] + sorted(df['gender'].unique().tolist())
    selected_gender = st.sidebar.selectbox("Género", genders)
    
    # Filtro por trabajo
    jobs = ['Todos'] + sorted(df['part_time_job'].unique().tolist())
    selected_job = st.sidebar.selectbox("Trabajo parcial", jobs)
    
    # Filtro por actividades extraescolares
    extra = ['Todos'] + sorted(df['extracurricular_participation'].unique().tolist())
    selected_extra = st.sidebar.selectbox("Actividades extraescolares", extra)
    
    # Aplicar filtros
    df_filtered = df.copy()
    
    if selected_gender != 'Todos':
        df_filtered = df_filtered[df_filtered['gender'] == selected_gender]
    
    if selected_job != 'Todos':
        df_filtered = df_filtered[df_filtered['part_time_job'] == selected_job]
    
    if selected_extra != 'Todos':
        df_filtered = df_filtered[df_filtered['extracurricular_participation'] == selected_extra]
    
    return df_filtered

def render(df):
    st.title("📊 Visión General")
    st.markdown("### Análisis exploratorio del dataset de rendimiento estudiantil")
    
    # Aplicar filtros
    df_filtered = apply_filters(df)
    
    # Mostrar información de filtrado
    st.info(f"📊 Mostrando **{len(df_filtered):,}** de **{len(df):,}** estudiantes ({len(df_filtered)/len(df)*100:.1f}%)")
    
    # ================================================================
    # GRÁFICA 1: MAPA DE CALOR DE CORRELACIONES
    # ================================================================
    st.subheader("1️⃣ Mapa de Calor: Correlaciones con exam_score")
    
    # Calcular correlaciones con exam_score - SOLO VARIABLES SIMPLES
    # Excluir variables compuestas como physical_health_score y distraction_hours
    simple_vars = [
        'study_hours_per_day', 'attendance_percentage', 'mental_health_rating',
        'sleep_hours', 'exercise_frequency', 'diet_quality_num',
        'social_media_hours', 'age', 'exam_score'
    ]
    
    correlations = df_filtered[simple_vars].corr()['exam_score'].sort_values(ascending=False)
    
    # Seleccionar top variables (excluyendo exam_score mismo)
    top_vars = correlations.drop('exam_score').head(8)
    
    # Crear matriz de correlación solo con las top variables + exam_score
    selected_cols = top_vars.index.tolist() + ['exam_score']
    corr_matrix = df_filtered[selected_cols].corr()
    
    fig1 = px.imshow(
        corr_matrix,
        labels=dict(color="Correlación"),
        x=selected_cols,
        y=selected_cols,
        color_continuous_scale='RdYlGn',
        zmin=-1,
        zmax=1,
        text_auto='.2f'
    )
    
    fig1.update_layout(
        title="Mapa de calor de las variables simples más correlacionadas",
        height=500
    )
    
    st.plotly_chart(fig1, use_container_width=True)
    
    st.success(f"""
    **📌 Conclusión:** Las horas de estudio (`study_hours_per_day`) tienen la correlación más alta 
    con el rendimiento académico ({correlations['study_hours_per_day']:.3f}), siendo el **factor más determinante** 
    para el éxito académico.
    
    **💡 Variables relacionadas:** Observamos que `sleep_hours`, `exercise_frequency` y `diet_quality_num` 
    están relacionadas entre sí. En la siguiente página, estas variables se combinan en un **Índice de Salud Física** 
    para obtener una correlación mayor que las individuales por separado.
    """)
    
    # ================================================================
    # GRÁFICA 2: HORAS DE ESTUDIO vs RENDIMIENTO
    # ================================================================
    st.markdown("---")
    st.subheader("2️⃣ Relación entre Horas de Estudio y Rendimiento")
    
    fig2 = px.scatter(
        df_filtered,
        x='study_hours_per_day',
        y='exam_score',
        color='exam_score',
        color_continuous_scale='Viridis',
        labels={
            'study_hours_per_day': 'Horas de Estudio por Día',
            'exam_score': 'Nota del Examen'
        },
        trendline='ols',
        trendline_color_override='red'
    )
    
    fig2.update_layout(
        title="Dispersión: Horas de Estudio vs Nota del Examen",
        height=450
    )
    
    st.plotly_chart(fig2, use_container_width=True)
    
    # Calcular promedio de nota por rango de horas
    df_filtered['study_range'] = pd.cut(
        df_filtered['study_hours_per_day'],
        bins=[0, 2, 4, 6, 10],
        labels=['0-2h', '2-4h', '4-6h', '6h+']
    )
    
    avg_by_range = df_filtered.groupby('study_range', observed=True)['exam_score'].mean()
    
    col1, col2, col3, col4 = st.columns(4)
    for idx, (rng, avg) in enumerate(avg_by_range.items()):
        with [col1, col2, col3, col4][idx]:
            st.metric(f"{rng}", f"{avg:.1f} pts")
    
    # ================================================================
    # GRÁFICA 3: RANKING DE FACTORES
    # ================================================================
    st.markdown("---")
    st.subheader("3️⃣ Ranking de Factores por Importancia")
    
    # Preparar datos para el ranking
    ranking_data = pd.DataFrame({
        'Factor': correlations.drop('exam_score').head(6).index,
        'Correlación': correlations.drop('exam_score').head(6).values
    })
    
    # Crear gráfico de barras horizontales
    fig3 = px.bar(
        ranking_data,
        y='Factor',
        x='Correlación',
        orientation='h',
        color='Correlación',
        color_continuous_scale='RdYlGn',
        text='Correlación'
    )
    
    fig3.update_traces(texttemplate='%{text:.3f}', textposition='outside')
    
    fig3.update_layout(
        title="Top 6 Factores con Mayor Correlación con exam_score",
        xaxis_title="Correlación con Nota del Examen",
        yaxis_title="",
        height=400,
        showlegend=False
    )
    
    st.plotly_chart(fig3, use_container_width=True)
    
    st.info(f"""
    **💡 Interpretación:** 
    - Correlación positiva (verde): A mayor valor, mayor nota
    - Correlación negativa (rojo): A mayor valor, menor nota
    - Las horas de estudio destacan claramente como el factor más influyente
    """)
