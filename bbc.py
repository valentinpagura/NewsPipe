import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import datetime
import os
from dotenv import load_dotenv

load_dotenv()
now = datetime.datetime.now()

def obtener_titulares_bbc(url):
    cabecera = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(url, headers=cabecera)
    soup = BeautifulSoup(response.content, 'html.parser')

    noticias_bbc = []

    for noticia in soup.find_all('h3')[:15]:
        texto = noticia.text.strip()
        if texto:
            noticias_bbc.append(texto)
    return noticias_bbc

def formatear_titulares_bbc(noticias_bbc):
    html = "<b>BBC Top Stories:</b><br><hr><br>\n"

    for x, titular in enumerate(noticias_bbc, 1):
        html += f"{x} :: {titular} <br>\n"

    html += "<br>------<br><br>End of Message"
    return html

url = "https://www.bbc.com/mundo"
titulares_dia_bbc = obtener_titulares_bbc(url)
titulares_dia_bbc_formateo = formatear_titulares_bbc(titulares_dia_bbc)
print(titulares_dia_bbc_formateo)

#Armado de email
SERVER = "smtp.gmail.com"
PORT = 587
FROM = os.getenv("EMAIL_USER")
TO = os.getenv("EMAIL_DESTINO")
SUBJECT = (f"BBC Top Stories {now.day}/{now.month}/{now.year}")
PASS = os.getenv("EMAIL_PASS")

msg = MIMEMultipart()
msg['From'] = FROM
msg['To'] = TO
msg['Subject'] = SUBJECT

msg.attach(MIMEText(titulares_dia_bbc_formateo, 'html'))
print("Iniciando email")
server = smtplib.SMTP(SERVER, PORT)
server.set_debuglevel(1) #visualizar posibles issues
server.ehlo()
server.starttls()
server.login(FROM, PASS)
server.sendmail(FROM, TO, msg.as_string())
print("Email enviado")

server.quit()
