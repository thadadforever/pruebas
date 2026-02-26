import requests
from bs4 import BeautifulSoup

# URL de la página que quieres scrapear
url = 'https://apiprod.bolchile.com/v1/premium/currency/trade'

# Establece las cabeceras con un User-Agent
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36'
}

# Realiza una solicitud GET a la página
response = requests.get(url, headers=headers)

# Verifica si la solicitud fue exitosa
if response.status_code == 200:
    # Analiza el contenido HTML
    soup = BeautifulSoup(response.text, 'html.parser')

    # Imprime el contenido de la cabecera <head>
    print(soup.head)

    # Si necesitas obtener información específica, por ejemplo, el precio del dólar
    # Asegúrate de inspeccionar la estructura HTML de la página
    # Aquí hay un ejemplo de cómo podrías buscar un elemento específico
    #precio_dolar = soup.find('div', class_='footer')  # Cambia esto según la estructura real
    #if precio_dolar:
    #   print(precio_dolar.text)
    #else:
    #3    print("No se encontró el precio del dólar.")
else:
    print(f'Error al acceder a la página: {response.status_code}')
   