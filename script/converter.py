import os
from PIL import Image

# Pasta onde estão as imagens
pasta = r"C:\Users\contg\OneDrive\Área de Trabalho\cortadas\LIVRO 2"

# Lista e ordena os arquivos
arquivos = sorted(os.listdir(pasta))

# Filtra apenas imagens (ex: .jpg, .png)
imagens = [arq for arq in arquivos if arq.lower().endswith((".png", ".jpg", ".jpeg"))]

# Abre todas as imagens
lista_imgs = [Image.open(os.path.join(pasta, img)).convert("RGB") for img in imagens]

# Salva em um único PDF
if lista_imgs:
    lista_imgs[0].save(r"C:\Users\contg\OneDrive\Área de Trabalho\cortadas\LIVRO 2\livro2.pdf", save_all=True, append_images=lista_imgs[1:])