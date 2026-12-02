#Abrir o arquivo e imprimir o número total de páginas.

#Juntar o texto de todas as páginas em uma string única.

#Criar uma função que receba o texto c
#completo e retorne uma lista com todas as datas encontradas no relatório, no formato dd/mm/aaaa.

#Criar uma função que, dada uma lista de produtos (exemplo: ["Mouse", "Monitor"]) e o texto completo, retorne a soma total de unidades vendidas para cada produto, considerando todas as páginas.

#Exemplo de saída:

#Mouse: 72 unidades  
#Monitor: 31 unidades  
#Gerar um arquivo de texto resumo_vendas.txt contendo um relatório simples, listando os produtos com suas quantidades totais vendidas e as datas de relatório encontradas.

def extrair_datas(texto):
    import re
    padrao = r'\b\d{2}/\d{2}/\d{4}\b'
    datas = re.findall(padrao, texto)
    return datas


def produtos_vendidos(texto, produtos):
    import re
    resultados = {}
    for produto in produtos:
        padrao = rf'{produto}\s*:\s*(\d+)\s*unidades'
        match = re.search(padrao, texto)
        if match:
            quantidade = int(match.group(1))
            resultados[produto] = quantidade
        else:
            resultados[produto] = 0
    return resultados


from pypdf import PdfReader

vendas = PdfReader('vendas.pdf') 

print(len(vendas.pages))

texto = ""
for pagina in vendas.pages:
    texto += pagina.extract_text()

datas_encontradas = extrair_datas(texto)

print("Datas encontradas:")
for data in datas_encontradas:
    print(data)
