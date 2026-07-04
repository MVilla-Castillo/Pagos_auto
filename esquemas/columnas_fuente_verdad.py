# Orden exacto de columnas de la fuente de verdad
# Fuente: PLANILLA PARA INGRESAR TRABAJO - hoja Planilla 2026

# Columnas que vienen del XLSX de entrada (nombres originales)
COLUMNAS_XLSX_ENTRADA = [
    'Fecha Salida',
    'Hora Salida desde UM',
    'Hora Retorno a UM',
    'Formato Actividad',
    'Establecimiento',
    'Monitor',
    'Monitor a cargo',
]

# Mapeo de nombres de entrada → nombres de salida
RENOMBRAR_COLUMNAS = {
    'Hora Salida desde UM': 'Hora Salida',
    'Hora Retorno a UM': 'Hora llegada',
}

# Columnas calculadas por el script
COLUMNAS_CALCULADAS = [
    'total horas Actividad',
    'Horas Orden Material',
    'Total Horas a Pagar',
    'Monto Alimentación',
]

COLUMNAS_MANUALES = [
    'MONITOR LIDER 20%',
    'MONTO LIQUIDO ACTIVIDAD',
    'Monto Liquido transporte traslado',
]

COLUMNAS_DERIVADAS = [
    'Monto LIQUIDO Total',
    'Retención',
    'Monto Bruto Total',
]

# Orden completo para exportación (igual que la fuente de verdad)
COLUMNAS_FUENTE_VERDAD = [
    'Fecha Salida',
    'Hora Salida',
    'Hora llegada',
    'total horas Actividad',
    'Horas Orden Material',
    'Total Horas a Pagar',
    'Formato Actividad',
    'Establecimiento',
    'Monitor',
    'MONITOR LIDER 20%',
    'MONTO LIQUIDO ACTIVIDAD',
    'Monto Liquido transporte traslado',
    'Monto Alimentación',
    'Monto LIQUIDO Total',
    'Retención',
    'Monto Bruto Total',
]