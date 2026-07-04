# Cálculo de bono de alimentación, horas trabajadas y monto liquido a pagar

import datetime
import pandas as pd
import numpy as np
import sys
import os

# Agregar la raiz del proyecto al path para poder importar config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from esquemas.reglas_alimentacion import (
    ACTIVIDADES_SIN_ALIMENTACION,
    TRAMOS_SALIDA,
    BLOQUES_LLEGADA,
    MONTOS_ALIMENTACION
)


def determinar_tramo_salida(hora_salida):
    """
    Determina el tramo de salida correspondiente a una hora dada.
    Si la hora coincide exactamente con el límite superior,
    se asigna al tramo actual, no al siguiente.
    """

    if hora_salida is None or not isinstance(hora_salida, datetime.time):
        return None

    for tramo in TRAMOS_SALIDA:
        if tramo['desde'] <= hora_salida < tramo['hasta']:
            return tramo['tramo']

    return None


def determinar_bloque_llegada(hora_llegada):
    """
    Determina el bloque de llegada correspondiente a una hora dada.
    Si la hora coincide exactamente con el límite superior,
    se asigna al bloque actual, no al siguiente.
    """
    if hora_llegada is None or not isinstance(hora_llegada, datetime.time):
        return None

    for bloque in BLOQUES_LLEGADA:
        if bloque['desde'] <= hora_llegada < bloque['hasta']:
            return bloque['bloque']

    return None

def convertir_hora(valor):
    """
    Convierte un valor de hora a datetime.time.
    Maneja los casos:
    - Ya es datetime.time: lo retorna directo
    - Es string tipo '09:00' o '09:00:00': lo parsea
    - Es None, NaN o '\xa0': retorna None

    Parámetros:
        valor: el valor a convertir

    Retorna:
        datetime.time o None
    """
    if valor is None:
        return None

    if isinstance(valor, datetime.time):
        return valor

    if isinstance(valor, str):
        valor_limpio = valor.strip()
        if valor_limpio == '' or valor_limpio == '\xa0':
            return None
        try:
            partes = valor_limpio.split(':')
            horas = int(partes[0])
            minutos = int(partes[1])
            return datetime.time(horas, minutos)
        except Exception:
            return None

    return None

def calcular_alimentacion_fila(hora_salida, hora_llegada, formato_actividad):

    hora_salida = convertir_hora(hora_salida)
    hora_llegada = convertir_hora(hora_llegada)

    if isinstance(formato_actividad, str):
        if formato_actividad.strip().upper() in ACTIVIDADES_SIN_ALIMENTACION:
            return 0

    if hora_salida is None or hora_llegada is None:
        return None

    if not isinstance(hora_salida, datetime.time):
        return None

    if not isinstance(hora_llegada, datetime.time):
        return None

    tramo = determinar_tramo_salida(hora_salida)
    bloque = determinar_bloque_llegada(hora_llegada)

    if tramo is None or bloque is None:
        return None
    

    clave = (tramo, bloque)
    monto = MONTOS_ALIMENTACION.get(clave, None)


    return monto


def calcular_horas_fila(hora_salida, hora_llegada):
    hora_salida = convertir_hora(hora_salida)
    hora_llegada = convertir_hora(hora_llegada)
    if hora_salida is None or hora_llegada is None:
        return None
    salida_dt = datetime.datetime.combine(datetime.date.today(), hora_salida)
    llegada_dt = datetime.datetime.combine(datetime.date.today(), hora_llegada)
    delta = llegada_dt - salida_dt
    return round(delta.total_seconds() / 3600, 2)


def aplicar_calculo_horas(df, col_hora_salida, col_hora_llegada):
    df['total horas Actividad'] = df.apply(
        lambda fila: calcular_horas_fila(fila[col_hora_salida], fila[col_hora_llegada]),
        axis=1
    )
    df['Horas Orden Material'] = 1
    df['Total Horas a Pagar'] = df['total horas Actividad'] + df['Horas Orden Material']
    return df


def aplicar_calculo_alimentacion(df, col_hora_salida, col_hora_llegada, col_formato_actividad):
    """
    Aplica el cálculo de alimentación a todo el DataFrame.
    Crea una columna nueva 'alimentacion_calculada' con el monto por fila.
    No modifica las columnas originales.

    Parámetros:
        df (pd.DataFrame): DataFrame con los datos de la planilla
        col_hora_salida (str): nombre de la columna de hora de salida
        col_hora_llegada (str): nombre de la columna de hora de llegada
        col_formato_actividad (str): nombre de la columna de tipo de actividad

    Retorna:
        pd.DataFrame: el mismo DataFrame con la columna 'alimentacion_calculada' agregada
    """

    # Aplicar el cálculo fila por fila
    df['Monto Alimentación'] = df.apply(
        lambda fila: calcular_alimentacion_fila(
            fila[col_hora_salida],
            fila[col_hora_llegada],
            fila[col_formato_actividad]
        ),
        axis=1
    )

    # Reporte básico del resultado
    total_filas = len(df)
    calculadas = df['Monto Alimentación'].notnull().sum()
    sin_calculo = df['Monto Alimentación'].isnull().sum()
    sin_alimentacion = (df['Monto Alimentación'] == 0).sum()

    print(f"Total filas procesadas: {total_filas}")
    print(f"Con alimentación calculada: {calculadas - sin_alimentacion}")
    print(f"Sin alimentación (FICHAS/TLMK): {sin_alimentacion}")
    print(f"Sin cálculo posible (datos faltantes): {sin_calculo}")

    return df