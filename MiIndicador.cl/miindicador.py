import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import timedelta
import urllib3

# Suprimir advertencia de SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

try:
    # Obtener datos del dólar desde Mindicador.cl
    url = "https://mindicador.cl/api/dolar"
    response = requests.get(url, timeout=10, verify=False)
    response.raise_for_status()
    data = response.json()
    
    # Convertir la serie histórica en DataFrame
    valores = data.get("serie", [])
    if not valores:
        print("Error: No hay datos disponibles")
        exit(1)
    
    df = pd.DataFrame(valores)
    df["fecha"] = pd.to_datetime(df["fecha"])
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df.set_index("fecha", inplace=True)
    df.sort_index(inplace=True)
    
    # Usar todos los datos disponibles
    df_6m = df
    
    # Validar que hay datos
    if df_6m.empty:
        print("Error: No hay datos para los últimos 6 meses")
        exit(1)
    
    # Encontrar mínimo y máximo
    idx_min = df_6m["valor"].idxmin()
    idx_max = df_6m["valor"].idxmax()
    val_min = df_6m["valor"].min()
    val_max = df_6m["valor"].max()
    
    # Graficar
    plt.figure(figsize=(12, 6))
    plt.plot(df_6m.index, df_6m["valor"], marker="o", linestyle="-", color="blue", linewidth=2)
    
    # Marcar mínimo y máximo
    plt.scatter([idx_min], [val_min], color="red", s=100, zorder=5, label=f"Mínimo: ${val_min:.0f}")
    plt.scatter([idx_max], [val_max], color="green", s=100, zorder=5, label=f"Máximo: ${val_max:.0f}")
    
    # Etiquetas en los puntos
    plt.annotate(f"${val_min:.0f}", xy=(idx_min, val_min), xytext=(5, -15), 
                textcoords="offset points", fontsize=9, color="red", 
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.7))
    plt.annotate(f"${val_max:.0f}", xy=(idx_max, val_max), xytext=(5, 10), 
                textcoords="offset points", fontsize=9, color="green",
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.7))
    
    plt.title("Tendencia del dólar observado en Chile (últimos 6 meses)")
    plt.xlabel("Fecha")
    plt.ylabel("Valor en CLP")
    plt.grid(True, alpha=0.3)
    plt.legend(loc="best")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
except requests.exceptions.RequestException as e:
    print(f"Error al conectar con la API: {e}")
except KeyError as e:
    print(f"Error en la estructura de datos: {e}")
except Exception as e:
    print(f"Error inesperado: {e}")