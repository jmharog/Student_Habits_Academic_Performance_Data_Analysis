# =====================================
# CONFIGURACIÓN DE PÁGINA
# =====================================
PAGE_CONFIG = {
    "page_title": "Análisis de Rendimiento Estudiantil según sus Hábitos",
    "page_icon": "📊",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# =====================================
# PALETA DE COLORES
# =====================================
# Colores consistentes en toda la aplicación para mejor UX
# Códigos hexadecimales de colores (#RRGGBB)
COLORS = {
    # Colores generales para elementos de UI
    'primary': '#1f77b4',    # Azul principal (gráficos y elementos destacados)
    'success': '#2ecc71',    # Verde (indicadores positivos/éxito)
    'danger': '#e74c3c',     # Rojo (alertas/errores)
    'warning': '#f39c12',    # Naranja (advertencias)
    'info': '#3498db',       # Azul claro (información)
    
    # Colores específicos para variables académicas
    'study': '#1f77b4',      # Azul - Estudio
    'attendance': '#2ca02c', # Verde - Asistencia
    'sleep': '#ff7f0e',      # Naranja - Sueño
    'exercise': '#e74c3c',   # Rojo - Ejercicio
    'mental': '#9b59b6',     # Morado - Salud mental
    
    # Colores para categorías binarias (Yes/No)
    'yes': '#3498db',        # Azul - Sí
    'no': '#e74c3c',         # Rojo - No
    
    # Colores para calidad de dieta
    'poor': '#e74c3c',       # Rojo - Pobre
    'fair': '#f39c12',       # Naranja - Regular
    'good': '#27ae60',       # Verde - Buena
}

# =====================================
# LABELS Y TRADUCCIONES
# =====================================
LABELS = {
    # Variables principales
    'study_hours_per_day': 'Horas de estudio diarias',
    'exam_score': 'Nota del examen',
    'attendance_percentage': '% de asistencia',
    'sleep_hours': 'Horas de sueño',
    'exercise_frequency': 'Días de ejercicio/semana',
    'mental_health_rating': 'Valoración salud mental (1-10)',
    'part_time_job': 'Trabajo parcial',
    'extracurricular_participation': 'Participación extracurricular',
    'diet_quality': 'Calidad de la dieta',
    
    # Otras variables
    'social_media_hours': 'Horas en redes sociales',
    'netflix_hours': 'Horas viendo Netflix',
    'internet_quality': 'Calidad de internet',
    'parental_education_level': 'Nivel educativo parental',
}

# =====================================
# CONFIGURACIÓN DE GRÁFICOS
# =====================================
CHART_CONFIG = {
    'trendline_color': '#d62728',  # Color de líneas de tendencia
    'scatter_size': 5,              # Tamaño de puntos en scatter
    'box_colors': ['#3498db', '#e74c3c', '#2ecc71'],  # Colores para box plots
}

# =====================================
# RANGOS ÓPTIMOS (BASADOS EN INVESTIGACIÓN)
# =====================================
OPTIMAL_RANGES = {
    'sleep_hours': (7, 8),          # Horas óptimas de sueño
    'exercise_frequency': (3, 5),   # Días óptimos de ejercicio/semana
    'study_hours_per_day': (4, 6),  # Horas óptimas de estudio
    'social_media_hours': (0, 2),   # Horas máximas recomendadas
}