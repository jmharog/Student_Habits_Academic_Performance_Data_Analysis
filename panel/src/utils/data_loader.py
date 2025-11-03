import streamlit as st
import pandas as pd
from pathlib import Path

@st.cache_data
def load_data(filepath="data/student_performance_clean.csv"):
    """
    Carga el dataset limpio de rendimiento estudiantil.
    Usa cache de Streamlit para evitar recargas innecesarias.
    
    Args:
        filepath (str): Ruta al archivo CSV
        
    Returns:
        pd.DataFrame: DataFrame con los datos cargados
    """
    try:
        # Verificar que el archivo existe
        if not Path(filepath).exists():
            st.error(f"❌ No se encontró el archivo: {filepath}")
            st.stop()
        
        # Cargar datos
        df = pd.read_csv(filepath)
        
        # Validación básica
        required_columns = [
            'student_id', 'study_hours_per_day', 'exam_score',
            'mental_health_rating', 'physical_health_score', 'distraction_hours'
        ]
        
        missing_cols = [col for col in required_columns if col not in df.columns]
        if missing_cols:
            st.error(f"❌ Faltan columnas requeridas: {missing_cols}")
            st.stop()
        
        return df
        
    except Exception as e:
        st.error(f"❌ Error al cargar los datos: {str(e)}")
        st.stop()

@st.cache_data
def get_summary_stats(df):
    """
    Calcula estadísticas resumidas del dataset.
    
    Args:
        df (pd.DataFrame): DataFrame con los datos
        
    Returns:
        dict: Diccionario con estadísticas clave
    """
    return {
        'total_students': len(df),
        'avg_score': df['exam_score'].mean(),
        'avg_study_hours': df['study_hours_per_day'].mean(),
        'avg_attendance': df['attendance_percentage'].mean(),
        'students_with_job': (df['part_time_job'] == 'Yes').sum(),
        'students_extracurricular': (df['extracurricular_participation'] == 'Yes').sum(),
    }

def filter_data(df, filters):
    """
    Aplica filtros al DataFrame.
    
    Args:
        df (pd.DataFrame): DataFrame original
        filters (dict): Diccionario con filtros a aplicar
        
    Returns:
        pd.DataFrame: DataFrame filtrado
    """
    df_filtered = df.copy()
    
    for column, values in filters.items():
        if isinstance(values, tuple):  # Rango numérico
            df_filtered = df_filtered[
                (df_filtered[column] >= values[0]) & 
                (df_filtered[column] <= values[1])
            ]
        elif isinstance(values, list):  # Lista de valores categóricos
            df_filtered = df_filtered[df_filtered[column].isin(values)]
        else:  # Valor único
            df_filtered = df_filtered[df_filtered[column] == values]
    
    return df_filtered