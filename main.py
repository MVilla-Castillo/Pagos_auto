import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.calculo import aplicar_calculo_horas, aplicar_calculo_alimentacion, aplicar_calculo_pagos
from src.load import exportar_resultado
from esquemas.columnas_fuente_verdad import RENOMBRAR_COLUMNAS


def main(ruta_entrada, ruta_excel_salida, efectividad_por_monitor=None):

    if efectividad_por_monitor is None:
        efectividad_por_monitor = {}

    print("Cargando datos...")
    df = pd.read_excel(ruta_entrada)

    df = df.rename(columns=RENOMBRAR_COLUMNAS)

    print("Calculando horas...")
    df = aplicar_calculo_horas(df, 'Hora Salida', 'Hora llegada')

    print("Calculando alimentacion...")
    df = aplicar_calculo_alimentacion(
        df=df,
        col_hora_salida='Hora Salida',
        col_hora_llegada='Hora llegada',
        col_formato_actividad='Formato Actividad'
    )

    print("Calculando pagos...")
    df = aplicar_calculo_pagos(df, efectividad_por_monitor)

    print("Exportando resultado...")
    exportar_resultado(df, ruta_excel_salida)


if __name__ == '__main__':
    main(
        ruta_entrada='data/raw/datos_nuevos.xlsx',
        ruta_excel_salida='data/processed/resultado_para_pegar.xlsx'
    )
