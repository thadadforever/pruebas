'''
Created on 06-05-2024

@author: Tufic
'''
import requests
import time
import datetime
import logging
import os
import pandas as pd

# Define la función para establecer el título de la ventana
def set_title(title):
    os.system("title " + title)

# Llama a la función y pasa el título que deseas
set_title("Precio Datatec MID")

hora_tope = datetime.time(18, 0, 0)  # Hora a la que quieres que se detenga el ciclo

# Crear el directorio 'log' si no existe
if not os.path.exists('log'):
    os.makedirs('log')

# Configurar el logger
logger = logging.getLogger()
logger.setLevel(logging.ERROR)

# Crear un manejador de archivo
fechalog = datetime.datetime.now().strftime('%Y-%m-%d')
file_handler = logging.FileHandler('log/mylog_MID' + fechalog + '.log', mode='w')
file_handler.setLevel(logging.ERROR)

# Crear un formateador para el registro
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)

# Agregar el manejador al logger
logger.addHandler(file_handler)

print("\n##########################")
amb = input("\nSeleccione Ambiente 1=Test - 2=Producción : ")
print("\n##########################")

def ambiente(argument):
    
    switcher = {
        1:  ('http://200.12.144.157:8050/usd-clp-mid'),
        2:  ('http://200.12.145.50:8050/usd-clp-mid')
    }
    
    url = switcher.get(argument, ("Opción inválida", "Opción inválida"))
    
    return url

url = ambiente(int(amb))

print("URL:", url)

'''url = 'http://200.12.145.50:8050/usd-clp-mid'
urlPair = 'http://200.12.145.50:8050/global-currency-rate/?Identifiers=USDCLP, EURUSD, USDMXN'

url = 'http://200.12.144.157:8050/usd-clp-mid'
urlPair = 'http://200.12.144.157:8050/global-currency-rate/?Identifiers=USDCLP, EURUSD, USDMXN'
'''

#username = 'Test'

print("\n##########################")
username = input("\nINGRESE USUARIO : ")
print("\n##########################")
password = 'Datatec2m#'

while True:
    
    ahora = datetime.datetime.now().time()
    
    if ahora >= hora_tope:
        break
    
    response = requests.get(url, auth=(username, password))
    
    hora_actual = datetime.datetime.now()
    hora_formateada = hora_actual.strftime('%H:%M:%S')  # Formato HH:MM:SS
    print("***************************************")
    print("***************************************")
    print("hora de consulta: ", hora_formateada )
    print("***************************************")
    
    if response.status_code == 200:
        data = response.json()
        
        df = pd.DataFrame.from_dict(data, orient='index')
        #print("Fecha y hora del mid: ", data['date'])
        #print("Precio MID Spot: ",data['px'])
        #print("-----------------------------------------------------\n")
        print(df)
    else:
        print('Error al hacer la solicitud MID:', response.status_code)
        print("-----------------------------------------------------\n")
        logger.error('Error al hacer la solicitud MID: %s', response.status_code)   
          
    time.sleep(1)  # Pausa de 1 segundo antes de hacer la siguiente solicitud
