import requests
import os
nome = input("Digite seu nome: ").strip()
prompt = input("Digite a descrição da imagem: ")

os.makedirs("imagens", exist_ok=True)

url = f"https://image.pollinations.ai/prompt/{prompt}"

imagem = requests.get(url)

arquivo_saida = f"imagens/{nome.lower()}.png"

with open(arquivo_saida, "wb") as arquivo:
    arquivo.write(imagem.content)

print(f"\nImagem salva em: {arquivo_saida}")