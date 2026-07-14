from google_play_scraper import Sort, reviews
from config import Config
from utils import Utils
from collections import Counter
from banco.banco_csv import BancoCSV


#criar banco de dados
banco = BancoCSV()


# Recolhendo os dados da API (Apenas os 3 aplicativos ativos)
whatsApp = reviews(
    "com.whatsapp",
    "pt",
    "br",
    Sort.NEWEST,
    500
)

instagram = reviews(
    "com.instagram.android",
    "pt",
    "br",
    Sort.NEWEST,
    500
)

spotify = reviews (
    "com.spotify.music",
    "pt",
    "br",
    Sort.NEWEST,
    500
)

nomeApps = ["WhatsApp", "Instagram", "Spotify"]

contador = 0 

# limpando as chaves desnecessarias e mantendo os dados originais e guardando numa lista
appsChavesBasicas = {}
for appApiDatas in [whatsApp, instagram, spotify]:
    appsChavesBasicas[nomeApps[contador]] = Config.tratarDadosBrutos(appApiDatas[0])
    contador += 1

# Filtrando os dados da API
configWhatsApp = Config(whatsApp[0])
configInstagram = Config(instagram[0])
configSpotify = Config(spotify[0])


# Gerando os objetos configurados
appWhatsApp = Utils(configWhatsApp.limparComentario())
appInstagram = Utils(configInstagram.limparComentario())
appSpotify = Utils(configSpotify.limparComentario())

# bindando os apps filtrados
for app in [appWhatsApp, appInstagram, appSpotify]:
	app.colherInformacoesAplicativo() # todos os aplicativos já estando com os dados recolhidos prontos para uso
      
# recolhendo os dados finais de comparação
def maiorAvaliacao(appsConfigurados: list): #lista das avaliacoes de todos os apps appWhatsapp.estrela
    appMaiorAvaliacao = {
          "nomeApp": "",
          "mediaNota": 0
    }

    for app in appsConfigurados:
          if app["score"] > appMaiorAvaliacao["mediaNota"]:
                appMaiorAvaliacao["nomeApp"] = app["nomeApp"]
                appMaiorAvaliacao["mediaNota"] = app["score"]

    return appMaiorAvaliacao

def menorAvaliacao(appsConfigurados: list): #mesmo que o anterior, mas para a menor avaliação
      
    appMenorAvaliacao = {
        "nomeApp": "",
        "mediaNota": 6
      }

    for app in appsConfigurados:
            if app["score"] < appMenorAvaliacao["mediaNota"]:
                  appMenorAvaliacao["nomeApp"] = app["nomeApp"]
                  appMenorAvaliacao["mediaNota"] = app["score"]

    return appMenorAvaliacao

def principaisProblemas(appsConfigurados: list): #lista de principais Criticas appWhatsapp.principaisCriticas
    criticas = []

    for critica in appsConfigurados:
        criticas.extend(critica)

    return Counter(criticas).most_common(3)    

def principaisElogios(appsConfigurados: list): #mesmo que o anterior, mas para elogios appWhatsapp.principaisElogios
    elogios = []

    for elogio in appsConfigurados:
        elogios.extend(elogio)

    return Counter(elogios).most_common(3)


# salvando os dados no banco de dados
banco.salvar(appsChavesBasicas)

print(banco.carregar("WhatsApp"))