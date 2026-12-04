"""
🎨 TEMA VISUAL DEL DASHBOARD
============================
Este es el ÚNICO archivo que necesitas editar para cambiar cómo se ve la app.

Reglas:
    1. Cambia solo lo que está a la DERECHA del signo "=".
    2. Los colores van entre comillas y en formato hexadecimal: "#1d4ed8".
    3. No borres ningún nombre de la izquierda (la app los necesita).
    4. Guarda el archivo (Ctrl + S) y recarga la página del dashboard.

Si algo se daña, vuelve a copiar este archivo desde GitHub.
"""

# ---------------------------------------------------------------------------
# 1. TEXTOS DE LA APP
# ---------------------------------------------------------------------------
TITULO = "Mis ventas Nancy"
ICONO = "🛍️"  # emoji que aparece en el título y en la pestaña del navegador
SUBTITULO = (
    "Analiza tus ventas, descubre tendencias, identifica oportunidades "
    "y explora el rendimiento de tu negocio con gráficos interactivos."
)
PIE_DE_PAGINA = "Mis ventas Nancy · Streamlit + pandas + Plotly"

# ---------------------------------------------------------------------------
# 2. TIPOGRAFÍA
# ---------------------------------------------------------------------------
# Nombre de una fuente de Google Fonts
FUENTE = "Poppins"
TAMANO_TEXTO_GRAFICOS = 13  # tamaño de letra dentro de los gráficos

# ---------------------------------------------------------------------------
# 3. COLORES GENERALES
# ---------------------------------------------------------------------------
# Tema oscuro
MODO_OSCURO = True

COLOR_FONDO = "#181414"           # fondo oscuro
COLOR_TARJETAS = "#292020"        # tarjetas y barra lateral
COLOR_BORDES = "#493333"          # bordes rojizos oscuros
COLOR_TEXTO = "#F2E8DC"           # texto beige claro
COLOR_TITULOS = "#FFF5E9"         # títulos claros
COLOR_TEXTO_SECUNDARIO = "#C2ADA0"  # textos secundarios beige
COLOR_PRINCIPAL = "#D62828"       # rojo principal

# ---------------------------------------------------------------------------
# 4. ENCABEZADO (el banner grande de arriba)
# ---------------------------------------------------------------------------
# Degradado de 3 colores: inicio → centro → final
ENCABEZADO_COLOR_1 = "#650D0D"
ENCABEZADO_COLOR_2 = "#A71919"
ENCABEZADO_COLOR_3 = "#D62828"
ENCABEZADO_COLOR_TEXTO = "#FFF5E9"

# ---------------------------------------------------------------------------
# 5. FORMA
# ---------------------------------------------------------------------------
REDONDEO = 18  # qué tan redondeadas son las esquinas
SOMBRAS = True  # True = tarjetas con sombra · False = diseño plano

# ---------------------------------------------------------------------------
# 6. COLORES DE LOS GRÁFICOS
# ---------------------------------------------------------------------------
# Colores para las categorías, en orden.
# Paleta de 8 colores diferenciados.
PALETA = [
    "#E63946",  # Rojo
    "#F4A261",  # Naranja
    "#E9C46A",  # Dorado
    "#2A9D8F",  # Verde azulado
    "#48CAE4",  # Azul claro
    "#4361EE",  # Azul intenso
    "#9B5DE5",  # Violeta
    "#F15BB5"   # Rosa
]

# Escala para valores de menor a mayor
SECUENCIAL = [
    "#FCE8E8",
    "#F5B7B7",
    "#EE8989",
    "#E65B5B",
    "#D62828",
    "#A71919",
    "#650D0D"
]

# Escala para correlaciones: negativo → cero → positivo
DIVERGENTE = [
    "#E63946",
    "#F4A6A6",
    "#493333",
    "#B8C9B5",
    "#2A9D8F"
]
