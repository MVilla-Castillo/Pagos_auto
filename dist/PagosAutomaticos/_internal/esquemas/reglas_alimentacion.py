# Reglas de negocio para el cálculo de bono de alimentación
# Fuente: TABLA PAGO MONITORES 2026 
# Última actualización: julio 2026

import datetime

ACTIVIDADES_SIN_ALIMENTACION = ['FICHAS', 'TLMK']

TRAMOS_SALIDA = [
    {
        'tramo': 'T1',
        'desde': datetime.time(5, 0),
        'hasta': datetime.time(7, 45)
    },
    {
        'tramo': 'T2',
        'desde': datetime.time(7, 45),
        'hasta': datetime.time(12, 0)
    },
    {
        'tramo': 'T3',
        'desde': datetime.time(12, 0),
        'hasta': datetime.time(14, 30)
    },
    {
        'tramo': 'T4',
        'desde': datetime.time(14, 30),
        'hasta': datetime.time(18, 0)
    },
]

BLOQUES_LLEGADA = [
    {
        'bloque': 'A',
        'desde': datetime.time(9, 0),
        'hasta': datetime.time(13, 0)
    },
    {
        'bloque': 'B',
        'desde': datetime.time(13, 0),
        'hasta': datetime.time(14, 30)
    },
    {
        'bloque': 'C',
        'desde': datetime.time(14, 30),
        'hasta': datetime.time(18, 0)
    },
    {
        'bloque': 'D',
        'desde': datetime.time(18, 0),
        'hasta': datetime.time(20, 0)
    },
    {
        'bloque': 'E',
        'desde': datetime.time(20, 0),
        'hasta': datetime.time(23, 59)
    },
]

# Tabla de montos por combinación (tramo_salida, bloque_llegada)
# El valor 0 indica que no corresponde alimentación para esa combinación
MONTOS_ALIMENTACION = {
    ('T1', 'A'): 5200,
    ('T1', 'B'): 5200,
    ('T1', 'C'): 10400,
    ('T1', 'D'): 13000,
    ('T1', 'E'): 15600,
    ('T2', 'A'): 2100,
    ('T2', 'B'): 2100,
    ('T2', 'C'): 7300,
    ('T2', 'D'): 9900,
    ('T2', 'E'): 12500,
    ('T3', 'A'): 0,
    ('T3', 'B'): 0,
    ('T3', 'C'): 2100,
    ('T3', 'D'): 4700,
    ('T3', 'E'): 7300,
    ('T4', 'A'): 0,
    ('T4', 'B'): 0,
    ('T4', 'C'): 0,
    ('T4', 'D'): 2600,
    ('T4', 'E'): 5200,
}