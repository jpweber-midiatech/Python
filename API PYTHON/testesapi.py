import requests

params = {'usuario': 'murilo', 'id': 123}
try:
    response = requests.get('https://httpbin.org/get', params=params)
    print(f"URL requisitada: {response.url}")
    print(f"Status Code: {response.status_code}")
    print("Resposta JSON:", response.json())
except requests.RequestException as e:
    print("Erro na requisição GET:", e)
    