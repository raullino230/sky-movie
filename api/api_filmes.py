import requests


api_key = '75e7d564'
link_api = "http://www.omdbapi.com/"



def buscar_filmes(nome):

    parametros = {
        "apikey": api_key,
        "s": nome
    }

    resposta = requests.get(
        link_api,
        params=parametros
    )

    dados = resposta.json()

    filmes = []


    for filme in dados.get("Search", []):

        detalhes = requests.get(
            link_api,
            params={
                "apikey": api_key,
                "i": filme["imdbID"]
            }
        ).json()


        filme["Genre"] = detalhes.get("Genre")

        filmes.append(filme)


    return filmes




buscas = [
    "Marvel",
    "Batman",
    "Harry Potter",
    "Homem Aranha"
]




def pegar_categorias():

    filmes = {}


    for busca in buscas:

        filmes[busca] = buscar_filmes(busca)


    return filmes




def buscar_filme_id(id):

    parametros = {
        "apikey": api_key,
        "i": id
    }


    resposta = requests.get(
        link_api,
        params=parametros
    )


    return resposta.json()