import requests

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup

# Desactiva la verificación SSL
session = requests.Session()
session.verify = False

# Intenta obtener el controlador de Chrome
try:
    response = session.get('https://googlechromelabs.github.io/chrome-for-testing/latest-patch-versions-per-build.json')
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"Error al obtener el controlador: {e}")

# Inicializa las opciones de Chrome
options = Options()

# Desactivar la verificación de certificados SSL
requests.packages.urllib3.disable_warnings(requests.packages.urllib3.exceptions.InsecureRequestWarning)

# Inicializar el controlador de Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.get('https://apiprod.bolchile.com/v1/premium/currency/trade')

try:
    # Espera a que el contenido de la página esté cargado
    WebDriverWait(driver, 50).until(
        EC.presence_of_element_located((By.TAG_NAME, 'head'))
    )
    
    # Obtén el contenido de la página
    soup = BeautifulSoup(driver.page_source, 'html.parser')

    # Imprime el contenido de la cabecera <head>
    print(soup.head.prettify())  # Usa prettify() para una salida más legible

except Exception as e:
    print(f"Ocurrió un error: {e}")

finally:
    # Cierra el navegador
    driver.quit()