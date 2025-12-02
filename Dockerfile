# Utiliser Python 3.11 comme image de base
FROM python:3.11-slim

# Définir le répertoire de travail
WORKDIR /app

# Copier le fichier des dépendances
COPY requirements.txt .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copier tout le code de l'application
COPY . .

# Créer le dossier pour les fichiers statiques
RUN mkdir -p staticfiles

# Collecter les fichiers statiques
RUN python manage.py collectstatic --noinput

# Exposer le port 8000
EXPOSE 8000

# Script de démarrage qui exécute les migrations puis lance gunicorn
CMD python manage.py migrate && gunicorn --bind 0.0.0.0:8000 --workers 2 course_service.wsgi:application