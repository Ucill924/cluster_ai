import requests
import json

url = "https://api.novita.ai/gpu-instance/openapi/v1/products"

params = {
    "clusterId": "us-ca-nas-2",
    "billingMethod": "spot"
}

headers = {
    "Content-Type": "application/json",
    "Authorization": ""
}

response = requests.get(url, headers=headers, params=params)

# Tampilkan JSON dengan rapi
try:
    print(json.dumps(response.json(), indent=4))
except ValueError:
    print("Response bukan JSON:")
    print(response.text)
