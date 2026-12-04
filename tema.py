"""
🎨 TEMA VISUAL DEL DASHBOARD
============================
Este es el ÚNICO archivo que necesitas editar para cambiar cómo se ve la app.

Reglas:
  1. Cambia solo lo que está a la DERECHA del signo "=".
  2. Los colores van entre comillas y en formato hexadecimal: "#1d4ed8".
     Busca colores en: https://htmlcolorcodes.com/es/
  3. No borres ningún nombre de la izquierda (la app los necesita).
  4. Guarda el archivo (Ctrl + S) y recarga la página del dashboard.

Si algo se daña, vuelve a copiar este archivo desde GitHub.
"""

# ---------------------------------------------------------------------------
# 1. TEXTOS DE LA APP
# ---------------------------------------------------------------------------
TITULO = "Mis ventas"
ICONO = "🛍️"  # emoji que aparece en el título y en la pestaña del navegador
SUBTITULO = (
    "Analiza tus ventas, descubre tendencias, consulta tus resultados "
    "y explora el rendimiento de tu negocio con gráficos interactivos."
)
PIE_DE_PAGINA = "Mis ventas · Streamlit + pandas + Plotly"

# ---------------------------------------------------------------------------
# 2. TIPOGRAFÍA
# ---------------------------------------------------------------------------
# Nombre de una fuente de Google Fonts (https://fonts.google.com), por ejemplo:
# "Inter", "Poppins", "Roboto", "Montserrat", "Nunito", "Lato"
FUENTE = "Poppins"
TAMANO_TEXTO_GRAFICOS = 13  # tamaño de letra dentro de los gráficos

# ---------------------------------------------------------------------------
# 3. COLORES GENERALES
# ---------------------------------------------------------------------------
# ¿Tema oscuro? Pon True y cambia también los colores de abajo a tonos oscuros
# (fondo y tarjetas oscuros, texto y títulos claros).
MODO_OSCURO = True

COLOR_FONDO = "#171514"           # fondo negro carbón
COLOR_TARJETAS = "#282321"        # tarjetas oscuras
COLOR_BORDES = "#51413A"          # bordes marrón cálido
COLOR_TEXTO = "#F3E9D9"           # texto beige claro
COLOR_TITULOS = "#FFF5E8"         # títulos blanco cálido
COLOR_TEXTO_SECUNDARIO = "#C2AD98"  # descripciones beige
COLOR_PRINCIPAL = "#C62828"       # rojo protagonista

# ---------------------------------------------------------------------------
# 4. ENCABEZADO (el banner grande de arriba)
# ---------------------------------------------------------------------------
# Es un degradado de 3 colores: inicio → centro → final
ENCABEZADO_COLOR_1 = "#7F1717"
ENCABEZADO_COLOR_2 = "#B32626"
ENCABEZADO_COLOR_3 = "#D94A3A"
ENCABEZADO_COLOR_TEXTO = "#FFF5E8"

# ---------------------------------------------------------------------------
# 5. FORMA
# ---------------------------------------------------------------------------
REDONDEO = 18  # qué tan redondeadas son las esquinas (0 = cuadradas, 30 = muy redondas)
SOMBRAS = True  # True = tarjetas con sombra · False = diseño plano

# ---------------------------------------------------------------------------
# 6. COLORES DE LOS GRÁFICOS
# ---------------------------------------------------------------------------
# Colores para las categorías, en orden (1.ª categoría, 2.ª, 3.ª…).
# Deja al menos 8 colores y procura que se distingan bien entre sí.
PALETA = [
    "#E53935",  # Rojo
    "#E6C89C",  # Beige
    "#F4A261",  # Naranja
    "#5DA9E9",  # Azul
    "#9B72CF",  # Violeta
    "#55B89A",  # Verde
    "#E879B9",  # Rosa
    "#D5D5D5"   # Gris claro
]

# Escala para valores de menor a mayor (del más claro al más oscuro)
SECUENCIAL = ["#F8D9C9", "#F2B5A3", "#E98B7C", "#DC6259", "#C62828", "#981D1D", "#5C1111"]

# Escala para correlaciones: negativo → cero → positivo
DIVERGENTE = ["#D94A3A", "#E9A39A", "#51413A", "#D8C5A8", "#55B89A"]
