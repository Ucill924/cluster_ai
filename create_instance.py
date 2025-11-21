import requests
import json

url = "https://api.novita.ai/gpu-instance/openapi/v1/gpu/instance/create"

payload = {
    "name": "prover1",
    "productId": "5090.16c96g",
    "gpuNum": 8,
    "rootfsSize": 199,
    "imageUrl": "ubuntu24:04",

    # Tidak pakai registry private → kosong
    "imageAuth": "",
    "imageAuthId": "",

    # Ports instance
    "ports": "22,57600,8081,5432,9001,9000,6379,443,8080",

    # Tidak pakai env
    "envs": [],

    # Tidak pakai tools → kosong
    "tools": [],

    "command": "",

    # cluster ID benar
    "clusterId": "us-ca-nas-2",

    # Tidak pakai storage tambahan
    "networkStorages": [],

    # VPC Network ID
    "networkId": "155c79eb-2ff9-4825-b908-46589915d037",

    "kind": "gpu",
    "month": 0,
    "billingMode": "spot"
}

headers = {
    "Content-Type": "application/json",
    "Authorization": "YOUR BEARER"
}

response = requests.post(url, json=payload, headers=headers)

print(json.dumps(response.json(), indent=4))
