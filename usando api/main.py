import requests

#cep = "01001000"  
#url = f"https://viacep.com.br/ws/{cep}/json/"

#resposta = requests.get(url)

#if resposta.status_code == 200:
#    print(resposta.json())

#else:
#    print("Erro ao consultar o CEP:")

resposta = requests.get("https://cdn2.thecatapi.com/images/z_k-oJ8xG.jpg")
if resposta.status_code == 200:
    with open("gato.jpg", "wb") as arquivo:
        arquivo.write(resposta.content)

    print("Imagem salva com sucesso!")

else:
    print("Erro ao baixar a imagem.")
