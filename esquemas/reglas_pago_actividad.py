# Reglas de pago por actividad según duración y tipo de monitor
# Fuente: TABLA PAGO MONITORES 2026
# Última actualización: julio 2026

RANGOS_DURACION = [
    {'rango': '1a2',  'min': 0, 'max': 2},
    {'rango': '2a4',  'min': 2, 'max': 4},
    {'rango': '4a6',  'min': 4, 'max': 6},
    {'rango': '6a8',  'min': 6, 'max': 8},
    {'rango': '8a12', 'min': 8, 'max': 12},
]

# Clave: (rango, tipo_monitor)
# tipo_monitor: 'asistente' o 'lider'
# liquido: monto base (menos 70% efectividad)
# efectividad_70: bono adicional cuando efectividad >= 70%
# Líquido total (>=70%) = liquido + efectividad_70

MONTOS_ACTIVIDAD = {
    ('1a2',  'asistente'): {'liquido': 4626,  'efectividad_70': 463},
    ('2a4',  'asistente'): {'liquido': 7196,  'efectividad_70': 720},
    ('4a6',  'asistente'): {'liquido': 9766,  'efectividad_70': 977},
    ('6a8',  'asistente'): {'liquido': 12336, 'efectividad_70': 1234},
    ('8a12', 'asistente'): {'liquido': 15420, 'efectividad_70': 1542},

    ('1a2',  'lider'): {'liquido': 6168,  'efectividad_70': 617},
    ('2a4',  'lider'): {'liquido': 8635,  'efectividad_70': 864},
    ('4a6',  'lider'): {'liquido': 11719, 'efectividad_70': 1172},
    ('6a8',  'lider'): {'liquido': 14803, 'efectividad_70': 1480},
    ('8a12', 'lider'): {'liquido': 18504, 'efectividad_70': 1850},
}
