import os       # Biblioteca para interagir com o Sistema Operacional (Pastas, Caminhos)
import shutil   # Biblioteca para operações de arquivos (Mover, Copiar)

EXTENSOES = {
    'Imagens':      ['.jpg', '.jpeg', '.png', '.svg'],
    'Documentos':   ['.pdf', '.txt', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx'],
    'Compactados':  ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Executaveis':  ['.exe', '.msi', '.sh'],
    'Scripts':      ['.py', '.js', '.html', '.css', '.ts', '.tsx'],
    'Audio':        ['.mp3', '.wav'],
    'Video':        ['.mp4', '.mkv'],
}

def obter_pasta_destino(extensao): # Recebe a extensão (EX, .pdf) e retorna o nome da pasta (Documentos) OU se nao tiver vai para Outros
    for pasta, exts in EXTENSOES.items():
        if extensao.lower() in exts: # .lower() garante que .PDF seja igual a .pdf
            return pasta
    return 'Outros'

def organizar_pasta(caminho_base): #Varre o diretório e move os arquivos.
    # verifica se a pasta existe no pc
    if not os.path.exists(caminho_base):
        print(f"Erro!: Pasta '{caminho_base}' não encontrada.")
        return

    print(f"Organizando: {caminho_base}...")

    # loop sobre cada item dentro da pasta
    for item in os.listdir(caminho_base):
        # monta o caminho completo do arquivo (ex: /home/tati/Downloads/foto.jpg)
        caminho_item = os.path.join(caminho_base, item)

        # ignora se for uma pasta  ou ignora o próprio arquivo 
        if os.path.isdir(caminho_item) or item == os.path.basename(__file__):
            continue

        #separa os nomes (ex 'foto' e '.jpg')
        nome, ext = os.path.splitext(item)
        
        # define para onde o arquivo vai
        pasta_destino_nome = obter_pasta_destino(ext)
        caminho_destino = os.path.join(caminho_base, pasta_destino_nome)

        # cria a pasta de destino se ela ainda não existir
        if not os.path.exists(caminho_destino):
            os.makedirs(caminho_destino)

        try:
            shutil.move(caminho_item, os.path.join(caminho_destino, item))
            print(f"Movido: {item} -> {pasta_destino_nome}/")
        except Exception as e:
            # se der erro, avisa e continua
            print(f"Erro ao mover {item}: {e}")

    print("Concluído!")

if __name__ == "__main__":
    PASTA_ALVO = "" 
    # deixe seu caminho acima na variavel PASTA_ALVO, o caminho deve ser onde vc quer organizar seus arquivos ex: /home/tati/Downloads
    organizar_pasta(PASTA_ALVO)