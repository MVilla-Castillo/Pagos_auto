# src/load.py
import pandas as pd
import openpyxl
from openpyxl.styles import Border, Side, Font, PatternFill, Alignment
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

        ws.column_dimensions[letra_columna].width = largo_maximo + 4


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