import requests

# Define the URL
#url = "https://apiprod.bolchile.com/v1/premium/currency/trade"
url = "https://apiqa.bolchile.com/v1/premium/currency/trade"

# Define the headers, including the Authorization token
headers = {
    "Authorization": "eyJraWQiOiJuTHlJeDh1cGk3SEs2RFJPSXp4TGQ1MUs4TjZ2R0g5WnI2cUY2RTVxcCtvPSIsImFsZyI6IlJTMjU2In0.eyJzdWIiOiI4MWMyNjkwMy0wYjZhLTQ1MWUtYjJkMy0zYTY2MzNhYzI3ZTQiLCJjb2duaXRvOmdyb3VwcyI6WyJQcmVtaXVtVXNlcnMiLCJVc2VycyJdLCJpc3MiOiJodHRwczpcL1wvY29nbml0by1pZHAudXMtZWFzdC0xLmFtYXpvbmF3cy5jb21cL3VzLWVhc3QtMV9xWXVEZDMzTGciLCJjbGllbnRfaWQiOiI1NTZ1M2dyNGFlNzRndHBtYmtvbGM0bGxicCIsIm9yaWdpbl9qdGkiOiI5NmU2MDdmNC0zMzRhLTQ0MTMtOTJlNi1jNzVlZmM0NjI2N2UiLCJldmVudF9pZCI6IjNjZWNmZDY3LWU1NGItNGRhYS1hNjk0LWM4N2Y2OTcwNzgzNCIsInRva2VuX3VzZSI6ImFjY2VzcyIsInNjb3BlIjoiYXdzLmNvZ25pdG8uc2lnbmluLnVzZXIuYWRtaW4iLCJhdXRoX3RpbWUiOjE3NjMxMzI4NDgsImV4cCI6MTc2MzEzNDk1NCwiaWF0IjoxNzYzMTMzMTU0LCJqdGkiOiI1NTczMDk4MC04OTFiLTQ5NGUtOGFlNy04NTY2N2NkMTZmMjIiLCJ1c2VybmFtZSI6IjgxYzI2OTAzLTBiNmEtNDUxZS1iMmQzLTNhNjYzM2FjMjdlNCJ9.Ze22eioqzWCHcJHn4gwrtkTlm1VZdApo8VOCUowzZayDzLSLVDOfT9S8quHKeyNrEcxKaDb72gS95REnb8SJ7vCAeYUi6FJ1Z6Sx-02FkDPLUTlp-yJuf9g6t5ssrBsteOnCSSFM0IaMf8OxYMrShaKEWyqdQex2bbaNiLxndZzL4Hpzklfj7Jl8XNGm0alz4foT7a5BRsB-K5F3fgS3w_MwwSz69lrX6r-XFOhQZzPmc5557VB5TB3-kkijE7LifU0YEdzp3t2UWFEGTXs8SuRMaA5rD7eTvyqU5kXJL3rq-NGNo4hsnezAs5fa6NlnlDwP_h3sXpLl4hUvn9ex7g",
    "Accept": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
}

# Make the GET request
response = requests.get(url, headers=headers)

# Check the response status code
if response.status_code == 200:
    # Parse the JSON response
    data = response.json()
    print(data)  # Print the data or process it as needed
else:
    print(f"Error: {response.status_code} - {response.text}")