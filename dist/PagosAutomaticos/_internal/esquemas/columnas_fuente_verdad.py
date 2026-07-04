# config/columnas_fuente_verdad.py
# Orden exacto de columnas de la fuente de verdad
# Fuente: PLANILLA PARA INGRESAR TRABAJO - hoja Planilla 2026

# Columnas que vienen del CSV de entrada
COLUMNAS_CSV = [
    'Fecha Salida',
    'Hora Salida',
    'Hora llegada',
    'total horas Actividad',
    'Horas Orden Material',
    'Total Horas a Pagar',
    'Formato Actividad',
    'Establecimiento',
    'Monitor',
]

# Columnas que ella llena manualmente (se exportan vacías)
COLUMNAS_MANUALES = [
    'MONITOR LIDER 20%',
    'MONTO LIQUIDO ACTIVIDAD',
    'Monto Liquido transporte traslado',
]

# Columnas calculadas por el script
COLUMNAS_CALCULADAS = [
    'Monto Alimentación',
]

# Columnas que dependen de otras calculadas (se calculan después)
COLUMNAS_DERIVADAS = [
    'Monto LIQUIDO Total',
    'Retención',
    'Monto Bruto Total',
]

# Orden completo para exportación (igual que la fuente de verdad)
COLUMNAS_FUENTE_VERDAD = (
    COLUMNAS_CSV +
    ['MONITOR LIDER 20%'] +
    ['MONTO LIQUIDO ACTIVIDAD'] +
    ['Monto Liquido transporte traslado'] +
    ['Monto Alimentación'] +
    ['Monto LIQUIDO Total'] +
    ['Retención'] +
    ['Monto Bruto Total']
)