# 📰 NewsPipe: Automated BBC Scraper & Secure Emailer

Este es un script de automatización desarrollado en Python diseñado para extraer, procesar y distribuir información periodística en tiempo real. Utilizando técnicas de Web Scraping, el bot analiza la estructura del portal de la BBC Mundo, identifica los 15 titulares principales del día y los despacha automáticamente mediante un correo electrónico formateado en HTML.

## 🚀 Características Principales

* **Web Scraping Preciso:** Extrae las últimas noticias en tiempo real utilizando `requests` y `BeautifulSoup4`.
* **Distribución Automatizada:** Formatea los datos en HTML y los envía mediante el protocolo SMTP (`smtplib` y `email.mime`).
* **Arquitectura Segura (Cloud-Ready):** Implementa `python-dotenv` para aislar y proteger credenciales sensibles en variables de entorno, evitando la exposición de contraseñas en el código fuente.

## 🛠️ Tecnologías Utilizadas

* Python 3
* BeautifulSoup4 (bs4)
* Requests
* SMTPLib
* Python-dotenv

## ⚙️ Instalación y Uso (Para desarrolladores)

Si deseas clonar y probar este proyecto en tu entorno local, sigue estos pasos:

1. **Clona el repositorio:**
   ```bash
   git clone [https://github.com/valentinpagura/NewsPipe.git](https://github.com/valentinpagura/NewsPipe.git)
   cd NewsPipe
   ```

2. **Instala las dependencias necesarias:**
   Asegúrate de tener Python instalado y ejecuta:
   ```bash
   pip install requests beautifulsoup4 python-dotenv
   ```

3. **Configura tus variables de entorno (Seguridad):**
   Crea un archivo llamado `.env` en la raíz del proyecto (este archivo está ignorado por Git por seguridad) y agrega tus credenciales. 
   *Nota: Si usas Gmail, recuerda generar una "Contraseña de Aplicación" en los ajustes de seguridad de tu cuenta de Google.*
   ```text
   EMAIL_USER=tu_correo@gmail.com
   EMAIL_PASS=tu_contraseña_de_aplicacion
   EMAIL_DESTINO=correo_receptor@ejemplo.com
   ```

4. **Ejecuta el script:**
   ```bash
   python bbc.py
   ```
   Revisa tu bandeja de entrada. ¡Deberías recibir las top 15 noticias del momento!

## 💡 Próximos Pasos (Roadmap)
- [ ] Implementar ejecución programada en la nube mediante **GitHub Actions** o cron jobs.
- [ ] Empaquetar el script en un contenedor **Docker** para mayor portabilidad.
