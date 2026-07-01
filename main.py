import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.calculo import aplicar_calculo_alimentacion
from src.load import exportar_resultado


def main(ruta_csv_entrada, ruta_excel_salida):
    """
    Flujo completo ETL:
    1. Carga el CSV con los datos nuevos
    2. Calcula el monto de alimentación
    3. Exporta el resultado listo para copiar a la fuente de verdad
    """
    # Paso 1: cargar
    print("Cargando datos...")
    df = pd.read_csv(ruta_csv_entrada)

    # Paso 2: calcular
    print("Calculando alimentación...")
    df = aplicar_calculo_alimentacion(
        df=df,
        col_hora_salida='Hora Salida',
        col_hora_llegada='Hora llegada',
        col_formato_actividad='Formato Actividad'
    )

    # Paso 3: exportar
    print("Exportando resultado...")
    exportar_resultado(df, ruta_excel_salida)


if __name__ == '__main__':
    main(
        ruta_csv_entrada='data/raw/datos_nuevos.csv',
        ruta_excel_salida='data/processed/resultado_para_pegar.xlsx'
    )