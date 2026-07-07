# src/load.py
import pandas as pd
import openpyxl
from openpyxl.styles import Border, Side, Font, PatternFill, Alignment, numbers
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from esquemas.columnas_fuente_verdad import COLUMNAS_FUENTE_VERDAD

def aplicar_bordes(ws):
    """
    Aplica bordes negros a todas las celdas con datos.
    No toca el encabezado (fila 1).
    """
    borde_negro = Border(
        left=Side(style='thin', color='000000'),
        right=Side(style='thin', color='000000'),
        top=Side(style='thin', color='000000'),
        bottom=Side(style='thin', color='000000')
    )

    fuente_normal = Font(underline='none')

    for fila in ws.iter_rows(
        min_row=2,
        max_row=ws.max_row,
        min_col=1,
        max_col=ws.max_column
    ):
        for celda in fila:
            celda.border = borde_negro
            celda.font = fuente_normal

def aplicar_encabezados(ws):
    """
    Aplica formato al encabezado: fondo azul oscuro, texto blanco y negrita.
    Igual que la fuente de verdad.
    """
    fondo_azul = PatternFill(
        start_color='1F3864',
        end_color='1F3864',
        fill_type='solid'
    )
    texto_blanco = Font(color='FFFFFF', bold=True)

    for celda in ws[1]:
        celda.fill = fondo_azul
        celda.font = texto_blanco
        celda.alignment = Alignment(horizontal='center', wrap_text=True)


def ajustar_ancho_columnas(ws):
    """
    Ajusta el ancho de cada columna al contenido más largo.
    """
    for columna in ws.columns:
        largo_maximo = 0
        letra_columna = columna[0].column_letter

        for celda in columna:
            if celda.value:
                largo_maximo = max(largo_maximo, len(str(celda.value)))

        ancho = max(int(largo_maximo * 0.75), 10)
        ws.column_dimensions[letra_columna].width = ancho


COLUMNAS_HORAS = ['total horas Actividad', 'Horas Orden Material', 'Total Horas a Pagar']

COLUMNAS_MONTOS = [
    'MONTO LIQUIDO ACTIVIDAD',
    'Monto Liquido transporte traslado',
    'Monto Alimentación',
    'Monto LIQUIDO Total',
    'Retención',
    'Monto Bruto Total',
]


def aplicar_formatos_celdas(ws):
    encabezados = {ws.cell(1, c).value: c for c in range(1, ws.max_column + 1)}

    col_fecha = encabezados.get('Fecha Salida')
    if col_fecha:
        for fila in range(2, ws.max_row + 1):
            celda = ws.cell(fila, col_fecha)
            celda.number_format = 'DD/MM/YYYY'

    for nombre_col in COLUMNAS_HORAS:
        col_idx = encabezados.get(nombre_col)
        if not col_idx:
            continue
        for fila in range(2, ws.max_row + 1):
            celda = ws.cell(fila, col_idx)
            if celda.value is not None:
                celda.value = celda.value / 24
                celda.number_format = '[h]:mm'

    for nombre_col in COLUMNAS_MONTOS:
        col_idx = encabezados.get(nombre_col)
        if not col_idx:
            continue
        for fila in range(2, ws.max_row + 1):
            ws.cell(fila, col_idx).number_format = '_($* #,##0_)'


def exportar_resultado(df, ruta_salida):
    """
    Exporta el DataFrame con formato visual igual a la fuente de verdad:
    - Bordes negros en todas las celdas
    - Encabezado azul oscuro con texto blanco
    - Columnas con ancho ajustado al contenido

    Parámetros:
        df (pd.DataFrame): DataFrame con los datos procesados
        ruta_salida (str): ruta donde se guarda el Excel de salida
    """
    # Crear DataFrame con columnas en orden correcto
    df_exportar = pd.DataFrame(columns=COLUMNAS_FUENTE_VERDAD)

    for columna in COLUMNAS_FUENTE_VERDAD:
        if columna in df.columns:
            df_exportar[columna] = df[columna].values
        else:
            df_exportar[columna] = None

    # Exportar a Excel sin formato primero
    df_exportar.to_excel(ruta_salida, index=False)

    # Abrir el archivo con openpyxl para aplicar formato
    wb = openpyxl.load_workbook(ruta_salida)
    ws = wb.active

    # Aplicar formato
    aplicar_encabezados(ws)
    aplicar_formatos_celdas(ws)
    aplicar_bordes(ws)
    ajustar_ancho_columnas(ws)

    # Guardar con formato aplicado
    wb.save(ruta_salida)

    print(f"Exportado: {len(df_exportar)} filas")
    print(f"Archivo: {ruta_salida}")
    print("Columnas con datos:")
    for col in COLUMNAS_FUENTE_VERDAD:
        if col in df.columns:
            print(f"  [x] {col}")
        else:
            print(f"  [ ] {col} (vacia)")