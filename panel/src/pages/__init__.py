# Este archivo permite que Python trate 'pages' como un paquete
# Puede estar vacío o importar las páginas para facilitar su uso

from . import pagina1_vision
from . import pagina2_salud
from . import pagina3_distracciones
from . import pagina4_conclusiones

__all__ = ['pagina1_vision', 'pagina2_salud', 'pagina3_distracciones', 'pagina4_conclusiones']