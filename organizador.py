import os
import shutil

# Caminho da pasta que será organizada
pasta = "pasta_teste"

# Tipos de arquivos
tipos = {
    "imagens": [".png", ".jpg", ".jpeg"],
    "documentos": [".pdf", ".txt", ".docx"],
    "audios": [".mp3", ".wav"],
    "videos": [".mp4", ".mkv"]
}

def organizar():
    for arquivo in os.listdir(pasta):
        caminho_arquivo = os.path.join(pasta, arquivo)

        if os.path.isfile(caminho_arquivo):
            nome, extensao = os.path.splitext(arquivo)

            for pasta_destino, extensoes in tipos.items():
                if extensao.lower() in extensoes:
                    
                    destino = os.path.join(pasta, pasta_destino)

                    if not os.path.exists(destino):
                        os.makedirs(destino)

                    shutil.move(caminho_arquivo, os.path.join(destino, arquivo))
                    print(f"{arquivo} movido para {pasta_destino}")
                    break

organizar()
print("Organização concluída!")