import os
from PIL import Image

# CONFIGURAÇÕES
pasta_entrada = r"C:\Users\contg\Downloads\Livro 1"
pasta_saida = r"C:\Users\contg\OneDrive\Área de Trabalho\cortadas\Livro 1"
pixels_corte_topo = 200                    # ← Quantos pixels cortar do topo
pixels_corte_fundo = 400                   # ← Quantos pixels cortar da parte de baixo
tamanho_final = (1320, 1680)                 # ← Redimensionar após corte (opcional)

# Criar pasta de saída se não existir
os.makedirs(pasta_saida, exist_ok=True)

def cortar_personalizado(imagem, corte_topo, corte_fundo):
    largura, altura = imagem.size

    # Calcula os limites do corte vertical
    topo = corte_topo
    fundo = altura - corte_fundo

    if topo >= fundo:
        raise ValueError("Corte inválido: topo maior que fundo. Verifique os valores.")

    # Corta a imagem mantendo a largura total
    imagem_cortada = imagem.crop((0, topo, largura, fundo))
    return imagem_cortada

# Processar todas as imagens da pasta
for nome_arquivo in os.listdir(pasta_entrada):
    if nome_arquivo.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif")):
        caminho_imagem = os.path.join(pasta_entrada, nome_arquivo)
        with Image.open(caminho_imagem) as img:
            img_convertida = img.convert("RGB")

            try:
                img_cortada = cortar_personalizado(img_convertida, pixels_corte_topo, pixels_corte_fundo)
                img_redimensionada = img_cortada.resize(tamanho_final)
                caminho_saida = os.path.join(pasta_saida, nome_arquivo)
                img_redimensionada.save(caminho_saida)
                print(f"✅ Processado: {nome_arquivo}")
            except Exception as e:
                print(f"⚠️ Erro ao processar {nome_arquivo}: {e}")

print("\n✅ Todas as imagens foram processadas.")