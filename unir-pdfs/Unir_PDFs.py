# Para rodar o código abaixo você irá precisar:
# Instalar a biblioteca "py -m pip install pypdf2"
# Colocar os arquivos que queira mesclar em uma pasta e apontar no código

import PyPDF2
import os

merger = PyPDF2.PdfMerger()

list_arquivos = os.listdir("Arquivos")
list_arquivos.sort()
print(list_arquivos)

for arquivo in list_arquivos:
    if ".pdf" in arquivo: # Validar se o arquivo é PDF
        merger.append(f"arquivos/{arquivo}")

merger.write("PDF Final.pdf")
