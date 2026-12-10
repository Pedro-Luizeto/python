import requests

url = "https://dog.ceo/api/breeds/image/random"

resposta = requests.get(url)

if resposta.status_code == 200:
    imagene_url = resposta.json()["message"]
    print(f"URL da imagem do cachorro: {imagene_url}")

else:
    print("Erro ao consultar a imagem do cachorro.")
    print('Tente novamente mais tarde.')