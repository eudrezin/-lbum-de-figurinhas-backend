import os
import glob

# pyrefly: ignore [missing-import]
from fastapi import FastAPI, HTTPException
# pyrefly: ignore [missing-import]
from fastapi.responses import FileResponse
# pyrefly: ignore [missing-import]
from fastapi.middleware.cors import CORSMiddleware


# Cria a instância principal da aplicação FastAPI
app = FastAPI()

# 1. Configura o middleware CORS para aceitar requisições de qualquer origem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Define caminhos absolutos para a pasta de imagens
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# 3. Lista chamada 'figurinhas' com as 30 figurinhas oficiais do Lakers Album.
# O imagem_url aponta para "/figurinhas/{id}/imagem"
# Apenas as figurinhas cujas imagens existem na pasta figurinhas/ estão ativas (ids 1, 2, 27).
# As demais figurinhas estão comentadas conforme solicitado.

figurinhas = [
    {
        "id": 1,
        "nome": "Magic Johnson",
        "categoria": "Lendas",
        "imagem_url": "/figurinhas/1/imagem"
    },
    {
        "id": 2,
        "nome": "Kareem Abdul-Jabbar",
        "categoria": "Lendas",
        "imagem_url": "/figurinhas/2/imagem"
    },
     {
         "id": 3,
         "nome": "Kobe Bryant",
         "categoria": "Lendas",
         "imagem_url": "/figurinhas/3/imagem"
     },
     {
         "id": 4,
         "nome": "Shaquille O'Neal",
         "categoria": "Lendas",
         "imagem_url": "/figurinhas/4/imagem"
     },
     {
         "id": 5,
         "nome": "Jerry West",
         "categoria": "Lendas",
         "imagem_url": "/figurinhas/5/imagem"
     },
     {
         "id": 6,
         "nome": "Pat Riley",
         "categoria": "Showtime",
         "imagem_url": "/figurinhas/6/imagem"
     },
     {
         "id": 7,
         "nome": "James Worthy",
         "categoria": "Showtime",
         "imagem_url": "/figurinhas/7/imagem"
     },
     {
         "id": 8,
         "nome": "Byron Scott",
         "categoria": "Showtime",
         "imagem_url": "/figurinhas/8/imagem"
     },
     {
         "id": 9,
         "nome": "Michael Cooper",
         "categoria": "Showtime",
         "imagem_url": "/figurinhas/9/imagem"
     },
     {
         "id": 10,
         "nome": "Jamaal Wilkes",
         "categoria": "Showtime",
         "imagem_url": "/figurinhas/10/imagem"
     },
     {
         "id": 11,
         "nome": "Phil Jackson",
         "categoria": "Anos 2000",
         "imagem_url": "/figurinhas/11/imagem"
     },
     {
         "id": 12,
         "nome": "Derek Fisher",
         "categoria": "Anos 2000",
         "imagem_url": "/figurinhas/12/imagem"
     },
     {
         "id": 13,
         "nome": "Robert Horry",
         "categoria": "Anos 2000",
         "imagem_url": "/figurinhas/13/imagem"
     }, 
     {
         "id": 14,
         "nome": "Rick Fox",
         "categoria": "Anos 2000",
         "imagem_url": "/figurinhas/14/imagem"
     },
     {
         "id": 15,
         "nome": "Brian Shaw",
         "categoria": "Anos 2000",
         "imagem_url": "/figurinhas/15/imagem"
     },
     {
         "id": 16,
         "nome": "Pau Gasol",
         "categoria": "Bi 2009-2010",
         "imagem_url": "/figurinhas/16/imagem"
     },
     {
         "id": 17,
         "nome": "Lamar Odom",
         "categoria": "Bi 2009-2010",
         "imagem_url": "/figurinhas/17/imagem"
     },
     {
         "id": 18,
         "nome": "Ron Artest",
         "categoria": "Bi 2009-2010",
         "imagem_url": "/figurinhas/18/imagem"
     },
         {
         "id": 19,
         "nome": "Luke Walton",
         "categoria": "Bi 2009-2010",
         "imagem_url": "/figurinhas/19/imagem"
     },
     {
            "id": 20,
         "nome": "Andrew Bynum",
         "categoria": "Bi 2009-2010",
         "imagem_url": "/figurinhas/20/imagem"
     },
     {
         "id": 21,
         "nome": "LeBron James",
         "categoria": "Era Moderna",
         "imagem_url": "/figurinhas/21/imagem"
     },
     {
         "id": 22,
         "nome": "Anthony Davis",
         "categoria": "Era Moderna",
         "imagem_url": "/figurinhas/22/imagem"
     },
     {
         "id": 23,
         "nome": "Frank Vogel",
         "categoria": "Era Moderna",
         "imagem_url": "/figurinhas/23/imagem"
     },
     {
         "id": 24,
         "nome": "Alex Caruso",
         "categoria": "Era Moderna",
         "imagem_url": "/figurinhas/24/imagem"
     },
     {
         "id": 25,
         "nome": "Rajon Rondo",
         "categoria": "Era Moderna",
         "imagem_url": "/figurinhas/25/imagem"
     },
     {
         "id": 26,
         "nome": "Austin Reaves",
         "categoria": "Futuro",
        "imagem_url": "/figurinhas/26/imagem"
     },
     {
        "id": 27,
        "nome": "Luka Dončić",
        "categoria": "Futuro",
         "imagem_url": "/figurinhas/27/imagem"
     },
     {
         "id": 28,
         "nome": "Rui Hachimura",
         "categoria": "Futuro",
         "imagem_url": "/figurinhas/28/imagem"
     },
     {
         "id": 29,
         "nome": "Jarred Vanderbilt",
         "categoria": "Futuro",
         "imagem_url": "/figurinhas/29/imagem"
     },
     {
         "id": 30,
         "nome": "Você",
         "categoria": "Futuro",
         "imagem_url": "/figurinhas/30/imagem"
      },
]   

# 4. Rota GET "/figurinhas" que retorna a lista de figurinhas ativas
@app.get("/figurinhas")
def listar_figurinhas():
    return figurinhas

# 5. Rota GET "/figurinhas/{id}/imagem" que serve as imagens
@app.get("/figurinhas/{id}/imagem")
def obter_imagem(id: int):
    # Usa glob para encontrar o arquivo com prefixo "{id:02d}[!0-9]*" na pasta figurinhas/
    caminho_busca = os.path.join(PASTA_IMAGENS, f"{id:02d}[!0-9]*")
    arquivos_encontrados = glob.glob(caminho_busca)
    
    # Retorna 404 se não encontrar
    if not arquivos_encontrados:
        raise HTTPException(status_code=404, detail="Imagem não encontrada")
    
    # Retorna FileResponse com o arquivo encontrado
    return FileResponse(arquivos_encontrados[0])
