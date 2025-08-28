FROM python:3.13.5-alpine

# Setăm directorul de lucru
WORKDIR /nb-iot
 
# Instalăm dependențele Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
 
# Copiem codul sursă
COPY . . 

# Variabile de mediu
ENV FLASK_APP=wsgi.py
ENV FLASK_ENV=production
ENV PORT=5000
 
# Expunem portul Flask
EXPOSE 5000
 
# Comandă pentru a rula aplicația cu Gunicorn
CMD ["gunicorn", "-k", "eventlet", "-w", "1", "-b", "0.0.0.0:5000", "wsgi:app"]
