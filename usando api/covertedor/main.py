import requests 

url = "https://economia.awesomeapi.com.br/last/USD-BRL"

dolar = float(input("Digite o valor em dólar: "))

resposta = requests.get(url)

if resposta.status_code == 200:
    cotacao = resposta.json()
    valor_em_reais = dolar * float(cotacao["USDBRL"]["bid"])
    print(f"O valor em reais é: R$ {valor_em_reais:.2f}")

else:
    print("Erro ao consultar a cotação do dólar.")
    print('Tente novamente mais tarde.')
