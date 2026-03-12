import requests
from bs4 import BeautifulSoup


def obtener_titulares(url):
    # 1. El "disfraz" para que la web no bloquee nuestro script
    cabeceras = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    respuesta = requests.get(url, headers=cabeceras)
    soup = BeautifulSoup(respuesta.text, 'html.parser')  #pasamos todo el crudo a html

    noticias_c5n = []

    # 2. Buscamos por la etiqueta 'h2', que es la estándar para titulares
    for noticia in soup.find_all('h2')[:10]:
        texto = noticia.text.strip()

        if texto:
            noticias_c5n.append(texto)

    return noticias_c5n  #caja con h2 lista!


def formateo_html(noticias_c5n): #le pasamos la caja
    html = "<b>C5N Top Stories:</b><br><hr><br>\n"

    for x, titular in enumerate(noticias_c5n, 1):
        html += f"{x} :: {titular} <br>\n"

    # 4. Esta línea ahora está fuera del bucle for (sin sangría)
    html += "<br>------<br><br>End of Message"

    return html



url = "https://www.c5n.com/"
titulares_dia = obtener_titulares(url)
titulares_dia_formateo = formateo_html(titulares_dia)
print(titulares_dia_formateo)