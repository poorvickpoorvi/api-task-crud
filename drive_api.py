import requests
from config import API_TOKEN

def call_api(method, url, body=None):
    headers = {
        "api_token": API_TOKEN,
        "Content-Type": "application/json"
    }

    print("\nREQUEST")
    print("Method:", method)
    print("URL:", url)
    if body:
        print("Body:", body)

    response = requests.request(
        method=method,
        url=url,
        headers=headers,
        json=body
    )

    print("\nRESPONSE")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    return response
