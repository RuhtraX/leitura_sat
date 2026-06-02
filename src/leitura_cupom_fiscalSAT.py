import cv2
from pyzbar import pyzbar
import re
import tkinter as tk
from tkinter import filedialog

def ler_qrcode_imagem(caminho_imagem):
    try:
        imagem = cv2.imread(caminho_imagem)
        decoded_objects = pyzbar.decode(imagem)

        if not decoded_objects:
            return None

        data = decoded_objects[0].data.decode()
        
        match = re.search(r'(.+?)\|(.+?)\|(.+)', data)

        if match:
            nf = match.group(1)
            data = match.group(2)
            preco = re.findall('.*\.\d{2}', match.group(3))
            cnpj = nf.replace('352407', '')
            return nf, data, preco[0], cnpj[:14] 
        else:
            return data

    except cv2.error as e:
        print(f"Erro ao ler a imagem: {e}")
        return None


def selecionar_imagem():
    root = tk.Tk()
    root.withdraw()

    caminho_imagem = filedialog.askopenfilename(
        initialdir="/",
        title="Selecione uma imagem",
        filetypes=(("Arquivos de imagem", "*.jpg *.jpeg *.png *.gif"), ("todos os arquivos", "*.*"))
    )

    if caminho_imagem:
        resultado = ler_qrcode_imagem(caminho_imagem)
        print(caminho_imagem)
        if resultado:
            if isinstance(resultado, tuple):
                nf, data, preco, cnpj = resultado
                print("NF:", nf if nf else "Não encontrado")
                print("Data:", data if data else "Não encontrado")
                print("Preço:", preco if preco else "Não encontrado")
                print("CNPJ:", cnpj if cnpj else "Não encontrado")
            else:
                print("Dados do QR Code:", resultado)
        else:
            print("QR Code não encontrado na imagem.")

if __name__ == "__main__":
    selecionar_imagem()
