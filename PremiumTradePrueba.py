import requests
import time

while True:
        
    # Define la URL
    #url = "https://apiprod.bolchile.com/v1/premium/currency/trade"
    url = "https://apiqa.bolchile.com/v1/premium/currency/trade"

    # Define los encabezados, incluido el token de autorización.
    headers = {
        "Authorization": "eyJraWQiOiJuTHlJeDh1cGk3SEs2RFJPSXp4TGQ1MUs4TjZ2R0g5WnI2cUY2RTVxcCtvPSIsImFsZyI6IlJTMjU2In0.eyJzdWIiOiI4MWMyNjkwMy0wYjZhLTQ1MWUtYjJkMy0zYTY2MzNhYzI3ZTQiLCJjb2duaXRvOmdyb3VwcyI6WyJQcmVtaXVtVXNlcnMiLCJVc2VycyJdLCJpc3MiOiJodHRwczpcL1wvY29nbml0by1pZHAudXMtZWFzdC0xLmFtYXpvbmF3cy5jb21cL3VzLWVhc3QtMV9xWXVEZDMzTGciLCJjbGllbnRfaWQiOiI1NTZ1M2dyNGFlNzRndHBtYmtvbGM0bGxicCIsIm9yaWdpbl9qdGkiOiI5NmU2MDdmNC0zMzRhLTQ0MTMtOTJlNi1jNzVlZmM0NjI2N2UiLCJldmVudF9pZCI6IjNjZWNmZDY3LWU1NGItNGRhYS1hNjk0LWM4N2Y2OTcwNzgzNCIsInRva2VuX3VzZSI6ImFjY2VzcyIsInNjb3BlIjoiYXdzLmNvZ25pdG8uc2lnbmluLnVzZXIuYWRtaW4iLCJhdXRoX3RpbWUiOjE3NjMxMzI4NDgsImV4cCI6MTc2MzEzNTEwMywiaWF0IjoxNzYzMTMzMzAzLCJqdGkiOiJhZjIwYzIwNS02ODVhLTRkYTAtOGUzYi0yNWY2OGNiYzZiMDYiLCJ1c2VybmFtZSI6IjgxYzI2OTAzLTBiNmEtNDUxZS1iMmQzLTNhNjYzM2FjMjdlNCJ9.TbJujDzlMcgUmh6EiatYEYGZr5VAdBv9bBZaca0aQ6-0EulWFD2bqpDrTjQvbjkfZULLjgRFnRypR28kgkUlnMQzF4tmMrCEleP5g7eZpQHjlR9hCfiQ4EJroFCqvTh0jPdQquTs0YTQrKu_Fh6x9rqO_502OfqGH113K4qDqUFqrqxWqVY1tj6iDsS4Wvyt_zgQYrWeNF9UQZR5GXoL2A1gs8axpl11en-6fER0E48LYa5vUuuqPN49oTdEFGODEV3i1eZ4kz43DRtpEJ76uOvUm_jqI4ciNrkZK7J24rfdOB6hJlTK28YArIckI_1eCd-5vDBrB_WwUHfwlFvnBg",
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
    }

    # Realiza el GET request
    response = requests.get(url, headers=headers)

    # Verifique el código de estado de respuesta
    if response.status_code == 200:
        # Analizar la respuesta JSON
        data = response.json()
        print(data)  # Muestra los datos o procesa según sea necesario
        print("-----------------------------------------------------------------------------------\n\n")
    else:
        print(f"Error: {response.status_code} - {response.text}")
        break
    time.sleep(1)
    
    
   
