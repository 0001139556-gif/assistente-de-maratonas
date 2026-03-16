import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


class AssistenteMaratona:

    def buscar_serie(self, titulo):
        try:
            url = f"http://www.omdbapi.com/?t={titulo}&apikey={API_KEY}"
            resposta = requests.get(url)
            dados = resposta.json()

            if dados["Response"] == "False":
                return {"erro": f"Série '{titulo}' não encontrada"}

            return {
                "titulo": dados["Title"],
                "ano": dados["Year"],
                "nota_imdb": dados["imdbRating"]
            }

        except Exception as e:
            return {"erro": str(e)}

    def buscar_series_favoritas(self):

        lista_series = [
            "Breaking Bad",
            "Stranger Things",
            "Naruto",
            "SerieQueNaoExiste"
        ]

        resultados = []

        for serie in lista_series:
            resultado = self.buscar_serie(serie)
            resultados.append(resultado)

        return resultados
