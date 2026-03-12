import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import datetime

now = datetime.datetime.now()

def obtener_titulos(url):
    cabeceras = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(url, headers=cabeceras)
    soup = BeautifulSoup(response.content, 'html.parser')

    noticias_ln = []

    for noticia in soup.find_all("h2")[:10]:
        texto = noticia.text.strip()
        if texto:
            noticias_ln.append(texto)
    return noticias_ln

def formateo_html2(noticias_ln):
    html = "<b>La Nacion Top Stories:</b><br><hr><br>\n"

    for x, titular in enumerate(noticias_ln):
        html += f"{x} :: {titular} <br>\n"

    html += "<br>------<br><br>End of Message"
    return html

url = "https://www.lanacion.com.ar/lnmas/"
titulares_dia_2 = obtener_titulos(url)
titulares_dia_2_formateo = formateo_html2(titulares_dia_2)
print(titulares_dia_2_formateo)

#ARMADO DE EMAIL
print("-----------------------------------------------------")

print("Enviando email")

#Conexiones de puertos y configs
SERVER = "smtp.gmail.com"
PORT = 587
FROM = "paguravalentin@gmail.com"
TO = "n.f.cirigliano@gmail.com"
SUBJECT = "La Nacion Top Stories"
PASS = "dqjkeceoztklbitx"

#Email - body
msg = MIMEMultipart()
msg["Subject"] = (f"La Nacion Top Stories - {now.day}/{now.month}/{now.year}")
msg["From"] = FROM
msg["To"] = TO

msg.attach(MIMEText(titulares_dia_2_formateo, "html"))

print("Iniciando email")
server = smtplib.SMTP(SERVER, PORT)
server.set_debuglevel(1) #visualizar posibles issues
server.ehlo()
server.starttls()
server.login(FROM, PASS)
server.sendmail(FROM, TO, msg.as_string())
print("Email enviado")

server.quit()