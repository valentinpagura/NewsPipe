import os

import requests
from bs4 import BeautifulSoup

import datetime

now = datetime.datetime.now()

#WEB SCRAPPING

# --- PASO 1: Solo conseguir los datos puros ---
def obtener_titulares(url):
    contenido = requests.get(url) #obtengo la url
    soup = BeautifulSoup(contenido.content, 'html.parser') #cambio todo a formato html

    noticias = []  #Aca van a estar los h2 que vayan siendo recorridos en el for

    for etiqueta in soup.find_all("h2")[:10]: #recorro los h2
        texto = etiqueta.text.strip()        #guardo cada h2 en la variable texto
        if texto:
            noticias.append(texto)         #texto se deposita en noticias (lista que habiamos creado vacia)

    return noticias

def formatear_a_html(titulares):
    html = "<b>Infobae Top Stories:</b><br><hr><br>\n"

    for i, titular in enumerate(titulares, 1):
        html += f"{i} :: {titular} <br>\n"
    html += "<br>------<br><br>End of Message"
    return html

# Definimos la URL que queremos analizar
url = 'https://www.infobae.com/'

# 1. Llamamos a la primera función y guardamos la caja con las noticias
mis_noticias = obtener_titulares(url)

# 2. Le pasamos esa caja a la segunda función y nos devuelve el texto HTML
resultado_html = formatear_a_html(mis_noticias)

# 3. ¡Ahora sí printeamos el resultado final!
print(resultado_html)
