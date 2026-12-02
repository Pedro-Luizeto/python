from pypdf import PdfReader

relatorio = PdfReader('relatorio_de_vendas.pdf')
print(len(relatorio.pages))

pagina1 = relatorio.pages[0]

texto = pagina1.extract_text()

print(texto)

relatorio.close()

