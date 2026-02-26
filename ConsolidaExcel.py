import pandas as pd
import glob
import os
from tkinter import Tk, filedialog

# Ocultar la ventana principal de Tkinter
Tk().withdraw()

# Seleccionar carpeta con archivos Excel
carpeta = filedialog.askdirectory(title="Selecciona la carpeta con los archivos Excel")

if not carpeta:
    print("⚠️ No se seleccionó ninguna carpeta. Operación cancelada.")
    exit()

# Buscar todos los archivos .xls y .xlsx
patrones = [
    os.path.join(carpeta, "*.xls"),
    os.path.join(carpeta, "*.xlsx")
]

archivos = []
for patron in patrones:
    archivos.extend(glob.glob(patron))

# Eliminar duplicados por si acaso
archivos = list(set(archivos))

if not archivos:
    print("⚠️ No se encontraron archivos Excel (.xls o .xlsx) en la carpeta seleccionada.")
    exit()

print(f"📁 Archivos encontrados: {len(archivos)}")
for archivo in archivos:
    print(f"   - {os.path.basename(archivo)}")

dataframes = []
errores = []

# Header por defecto (ajusta según tus archivos)
HEADER_ROW = 2

for archivo in archivos:
    try:
        print(f"📖 Leyendo: {os.path.basename(archivo)}")
        df = pd.read_excel(archivo, header=HEADER_ROW)
        
        # Validar que el DataFrame no esté vacío
        if df.empty:
            print(f"   ⚠️ Advertencia: {os.path.basename(archivo)} está vacío, se omite.")
            continue
            
        dataframes.append(df)
        print(f"   ✅ Leído correctamente ({len(df)} filas, {len(df.columns)} columnas)")
        
    except Exception as e:
        error_msg = f"Error al leer {os.path.basename(archivo)}: {str(e)}"
        errores.append(error_msg)
        print(f"   ❌ {error_msg}")

# Mostrar errores si los hay
if errores:
    print("\n⚠️ Errores encontrados:")
    for error in errores:
        print(f"   - {error}")

if not dataframes:
    print("\n❌ No se pudo leer ningún archivo válido. Operación cancelada.")
    exit()

# Validar que todos los DataFrames tengan las mismas columnas
print("\n🔍 Validando estructura de los archivos...")
columnas_base = set(dataframes[0].columns)
todos_iguales = True

for i, df in enumerate(dataframes[1:], start=1):
    columnas_actuales = set(df.columns)
    if columnas_base != columnas_actuales:
        todos_iguales = False
        print(f"   ⚠️ Advertencia: El archivo {i+1} tiene columnas diferentes.")
        print(f"      Columnas base: {sorted(columnas_base)}")
        print(f"      Columnas actuales: {sorted(columnas_actuales)}")

if not todos_iguales:
    respuesta = input("\n⚠️ Los archivos tienen estructuras diferentes. ¿Desea continuar? (s/n): ")
    if respuesta.lower() != 's':
        print("Operación cancelada.")
        exit()

# Seleccionar dónde guardar el archivo consolidado
salida = filedialog.asksaveasfilename(
    defaultextension=".xlsx",
    filetypes=[("Excel files", "*.xlsx")],
    title="Guardar consolidado como"
)

if not salida:
    print("⚠️ No se seleccionó un archivo para guardar el consolidado. Operación cancelada.")
    exit()

try:
    print("\n💾 Consolidando archivos...")
    consolidado = pd.concat(dataframes, ignore_index=True)
    
    print(f"📊 Total de filas consolidadas: {len(consolidado)}")
    print(f"📊 Total de columnas: {len(consolidado.columns)}")
    
    consolidado.to_excel(salida, index=False)
    print(f"\n✅ Consolidado creado con éxito en:")
    print(f"   {salida}")
    
except Exception as e:
    print(f"\n❌ Error al crear el archivo consolidado: {str(e)}")
