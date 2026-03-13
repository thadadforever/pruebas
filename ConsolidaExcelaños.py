import argparse
import math
import os
import re
import sys
from datetime import datetime
from tkinter import Tk, filedialog

import pandas as pd


HEADER_ROW = 2
MAX_EXCEL_ROWS = 1_048_576
MAX_DATA_ROWS_PER_SHEET = MAX_EXCEL_ROWS - 1
WRITE_CHUNK_ROWS = 50_000
STRICT_FILE_REGEX = re.compile(r"^transacciones[\s_-]+(\d{2})-(\d{2})-(\d{4})\.(xls|xlsx)$", re.IGNORECASE)
RELAXED_FILE_REGEX = re.compile(r"(\d{2})-(\d{2})-(\d{4})", re.IGNORECASE)


def mostrar_progreso(actual, total, prefijo="Progreso", ancho=30, detalle=""):
  if total <= 0:
    return

  porcentaje = int((actual / total) * 100)
  bloques = int((actual / total) * ancho)
  barra = "#" * bloques + "-" * (ancho - bloques)
  fin = "\n" if actual >= total else "\r"
  detalle_txt = f" | {detalle}" if detalle else ""
  mensaje = f"{prefijo}: [{barra}] {porcentaje}% ({actual}/{total}){detalle_txt}"

  ultimo_largo = getattr(mostrar_progreso, "_ultimo_largo", 0)
  if len(mensaje) < ultimo_largo:
    mensaje = mensaje + (" " * (ultimo_largo - len(mensaje)))

  print(mensaje, end=fin, flush=True)
  mostrar_progreso._ultimo_largo = 0 if actual >= total else len(mensaje)


def seleccionar_carpeta_input():
  Tk().withdraw()
  return filedialog.askdirectory(title="Selecciona carpeta con archivos transacciones dd-mm-yyyy.xls/.xlsx")


def seleccionar_carpeta_salida():
  Tk().withdraw()
  return filedialog.askdirectory(title="Selecciona carpeta donde guardar los consolidados por año")


def calcular_total_chunks(total_filas):
  chunks = 0
  restantes = total_filas

  while restantes > 0:
    filas_hoja = min(MAX_DATA_ROWS_PER_SHEET, restantes)
    chunks += math.ceil(filas_hoja / WRITE_CHUNK_ROWS)
    restantes -= filas_hoja

  return max(1, chunks)


def guardar_dataframe_en_excel(df, salida, nombre_hoja_base="Consolidado", on_progress=None, progreso_prefijo="Generando"):
  total_filas = len(df)
  total_chunks = calcular_total_chunks(total_filas)
  hojas = 0
  chunks_escritos = 0

  with pd.ExcelWriter(salida, engine="openpyxl") as writer:
    inicio_hoja_global = 0

    while inicio_hoja_global < total_filas:
      fin_hoja_global = min(inicio_hoja_global + MAX_DATA_ROWS_PER_SHEET, total_filas)
      filas_hoja = fin_hoja_global - inicio_hoja_global

      hojas += 1
      nombre_hoja = nombre_hoja_base if total_filas <= MAX_DATA_ROWS_PER_SHEET else f"{nombre_hoja_base}_{hojas}"
      inicio_en_hoja = 0

      while inicio_en_hoja < filas_hoja:
        inicio_chunk_global = inicio_hoja_global + inicio_en_hoja
        fin_chunk_global = min(inicio_chunk_global + WRITE_CHUNK_ROWS, fin_hoja_global)
        chunk = df.iloc[inicio_chunk_global:fin_chunk_global]

        primera_escritura_hoja = inicio_en_hoja == 0
        startrow = 0 if primera_escritura_hoja else inicio_en_hoja + 1

        chunk.to_excel(
          writer,
          index=False,
          sheet_name=nombre_hoja,
          header=primera_escritura_hoja,
          startrow=startrow,
        )

        inicio_en_hoja += len(chunk)
        chunks_escritos += 1
        if on_progress:
          on_progress(
            chunks_escritos,
            total_chunks,
            prefijo=progreso_prefijo,
            detalle=f"hoja {hojas}",
          )

      inicio_hoja_global = fin_hoja_global

  return hojas


def guardar_dataframe_en_csv(df, salida_csv):
  df.to_csv(salida_csv, index=False, encoding="utf-8-sig", sep=";")


def normalizar_primera_columna_como_fecha(df):
  if df.empty:
    return df

  primera_columna = df.columns[0]
  serie_original = df[primera_columna]
  serie_parseada = pd.to_datetime(serie_original, errors="coerce", dayfirst=True)

  if serie_parseada.notna().sum() == 0:
    return df

  serie_formateada = serie_parseada.dt.strftime("%d-%m-%Y")
  df[primera_columna] = serie_formateada.where(serie_parseada.notna(), serie_original)
  return df


def extraer_fecha_desde_nombre(nombre):
  strict_match = STRICT_FILE_REGEX.match(nombre)
  if strict_match:
    dd, mm, yyyy, _ext = strict_match.groups()
  else:
    relaxed_match = RELAXED_FILE_REGEX.search(nombre)
    if not relaxed_match:
      return None
    dd, mm, yyyy = relaxed_match.groups()

  try:
    return datetime(int(yyyy), int(mm), int(dd))
  except ValueError:
    return None


def obtener_archivos_con_fecha(carpeta):
  encontrados = []
  ignorados = []

  for nombre in os.listdir(carpeta):
    ruta = os.path.join(carpeta, nombre)
    if not os.path.isfile(ruta):
      continue

    if not nombre.lower().endswith((".xls", ".xlsx")):
      continue

    fecha = extraer_fecha_desde_nombre(nombre)
    if not fecha:
      ignorados.append(nombre)
      continue

    encontrados.append((fecha, ruta, nombre))

  encontrados.sort(key=lambda x: x[0])
  return encontrados, ignorados


def main():
  parser = argparse.ArgumentParser(
    description=(
      "Consolida archivos Excel con formato 'transacciones dd-mm-yyyy.xls/.xlsx' "
      "ordenados por fecha."
    )
  )
  parser.add_argument("--input-dir", help="Carpeta origen de archivos transacciones")
  parser.add_argument("--output-dir", help="Carpeta donde se guardaran los consolidados por año")
  parser.add_argument("--header-row", type=int, default=HEADER_ROW, help="Fila de cabecera para read_excel")
  args = parser.parse_args()

  carpeta = args.input_dir or seleccionar_carpeta_input()
  if not carpeta:
    print("No se selecciono carpeta de entrada. Operacion cancelada.")
    sys.exit(1)

  if not os.path.isdir(carpeta):
    print(f"La carpeta de entrada no existe: {carpeta}")
    sys.exit(1)

  salida_dir = args.output_dir or seleccionar_carpeta_salida()
  if not salida_dir:
    print("No se selecciono carpeta de salida. Operacion cancelada.")
    sys.exit(1)

  if not os.path.isdir(salida_dir):
    print(f"La carpeta de salida no existe: {salida_dir}")
    sys.exit(1)

  archivos_con_fecha, ignorados = obtener_archivos_con_fecha(carpeta)
  if not archivos_con_fecha:
    print("No se encontraron archivos validos en la carpeta seleccionada.")
    print("Se espera fecha en nombre con formato dd-mm-yyyy (ej: transacciones 02-03-2026.xlsx).")
    sys.exit(1)

  print(f"Archivos validos encontrados: {len(archivos_con_fecha)}")
  for fecha, _ruta, nombre in archivos_con_fecha:
    print(f"  - {nombre} ({fecha.strftime('%d-%m-%Y')})")

  if ignorados:
    print(f"\nArchivos Excel ignorados por formato/fecha invalida: {len(ignorados)}")
    for nombre in sorted(ignorados):
      print(f"  - {nombre}")

  dataframes = []
  errores = []
  vacios = []
  total_archivos = len(archivos_con_fecha)

  for indice, (fecha, ruta, nombre) in enumerate(archivos_con_fecha, start=1):
    try:
      df = pd.read_excel(ruta, header=args.header_row)

      if df.empty:
        vacios.append(nombre)
        continue

      # Se agrega columna tecnica para asegurar orden cronologico estable en el consolidado.
      df["__fecha_archivo"] = fecha
      dataframes.append(df)
    except Exception as exc:
      msg = f"Error al leer {nombre}: {exc}"
      errores.append(msg)
    finally:
      mostrar_progreso(indice, total_archivos, prefijo="Lectura de archivos")

  print("")

  if errores:
    print("\nErrores encontrados:")
    for err in errores:
      print(f"  - {err}")

  if vacios:
    print("\nArchivos vacios omitidos:")
    for nombre in vacios:
      print(f"  - {nombre}")

  if not dataframes:
    print("\nNo se pudo leer ningun archivo valido. Operacion cancelada.")
    sys.exit(1)

  print("\nConsolidando y ordenando por fecha...")
  consolidado = pd.concat(dataframes, ignore_index=True)
  consolidado = consolidado.sort_values(by="__fecha_archivo", kind="stable").reset_index(drop=True)
  anios_detectados = sorted(consolidado["__fecha_archivo"].dt.year.unique())

  print(f"Años detectados: {', '.join(str(y) for y in anios_detectados)}")

  total_xlsx_generados = 0
  total_csv_generados = 0
  total_anios = len(anios_detectados)
  for indice_anio, anio in enumerate(anios_detectados, start=1):
    print(f"\nGenerando consolidado{anio}.xlsx...")

    df_anio = consolidado[consolidado["__fecha_archivo"].dt.year == anio].copy()
    df_anio = df_anio.sort_values(by="__fecha_archivo", kind="stable").reset_index(drop=True)
    df_anio = df_anio.drop(columns=["__fecha_archivo"])
    df_anio = normalizar_primera_columna_como_fecha(df_anio)

    salida_anio = os.path.join(salida_dir, f"consolidado{anio}.xlsx")
    salida_csv_anio = os.path.join(salida_dir, f"consolidado{anio}.csv")

    try:
      hojas_generadas = guardar_dataframe_en_excel(
        df_anio,
        salida_anio,
        nombre_hoja_base=f"consolidado{anio}",
        on_progress=mostrar_progreso,
        progreso_prefijo=f"Generando {anio}",
      )
    except Exception as exc:
      print(f"Error al escribir salida {salida_anio}: {exc}")
      sys.exit(1)

    try:
      guardar_dataframe_en_csv(df_anio, salida_csv_anio)
    except Exception as exc:
      print(f"Error al escribir CSV {salida_csv_anio}: {exc}")
      sys.exit(1)

    total_xlsx_generados += 1
    total_csv_generados += 1
    print(f"\nConsolidado {anio} creado correctamente:")
    print(f"  {salida_anio}")
    print(f"  {salida_csv_anio}")
    print(f"Filas: {len(df_anio)}")
    print(f"Columnas: {len(df_anio.columns)}")
    if hojas_generadas > 1:
      print(f"Hojas: {hojas_generadas} (limite Excel: {MAX_EXCEL_ROWS} filas/hoja)")
    mostrar_progreso(indice_anio, total_anios, prefijo="Avance anual", detalle=f"Listo consolidado{anio}.xlsx")

  print(
    f"\nProceso finalizado. Archivos generados: "
    f"{total_xlsx_generados} xlsx y {total_csv_generados} csv"
  )


if __name__ == "__main__":
  main()
