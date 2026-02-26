import requests

# Define the URL for the request
url = "https://apiprod.bolchile.com/v1/premium/currency/trade"  # Replace with the actual URL

# Define the headers if needed (e.g., for a login request)
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
}

# Make the request (this could be a POST request to log in and get the token)
response = requests.post(url, headers=headers)  # Use .get() or .post() as needed

# Check if the request was successful
if response.status_code == 200:
    # Extract the Authorization token from the response headers
    auth_token = response.headers.get("Authorization")
    
    if auth_token:
        print("Authorization Token:", auth_token)
    else:
        print("Authorization token not found in response headers.")
else:
    print(f"Error: {response.status_code} - {response.text}")