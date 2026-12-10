import requests

nome = input("Digite o nome: ")

url = f"https://api.agify.io/?name={nome}"

resposta = requests.get(url)

if resposta.status_code == 200:
    idade = resposta.json()["age"]
    print(f"A idade média para o nome {nome} é: {idade}")

else:
    print("Erro ao consultar a idade média.")
    print('Tente novamente mais tarde.')