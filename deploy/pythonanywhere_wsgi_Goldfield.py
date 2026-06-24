# WSGI PythonAnywhere — compte Goldfield, domaine www.me-tech-sarl.com
# Web → www.me-tech-sarl.com → WSGI configuration file (remplacer tout le contenu)
#
# Générez DJANGO_SECRET_KEY sur PA :
#   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
#
# Static files (onglet Web → Static files) :
#   URL /static/  →  /home/Goldfield/site_entreprise/staticfiles
# Puis : cd ~/site_entreprise && bash deploy/pythonanywhere_setup.sh

import os
import sys

PROJECT_HOME = "/home/Goldfield/site_entreprise"
if PROJECT_HOME not in sys.path:
    sys.path.insert(0, PROJECT_HOME)

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
os.environ["PYTHONANYWHERE"] = "true"
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_SECRET_KEY"] = "REMPLACEZ-PAR-VOTRE-CLE-SECRET-GENEREE"
os.environ["DJANGO_ALLOWED_HOSTS"] = (
    "www.me-tech-sarl.com,"
    "me-tech-sarl.com"
)
os.environ["DJANGO_CSRF_TRUSTED_ORIGINS"] = (
    "https://www.me-tech-sarl.com,"
    "https://me-tech-sarl.com"
)

# E-mail — décommentez et remplissez après création d'un mot de passe d'application Gmail
# os.environ["EMAIL_HOST"] = "smtp.gmail.com"
# os.environ["EMAIL_PORT"] = "587"
# os.environ["EMAIL_USE_TLS"] = "True"
# os.environ["EMAIL_HOST_USER"] = "votre@gmail.com"
# os.environ["EMAIL_HOST_PASSWORD"] = "mot-de-passe-application-16-caracteres"
# os.environ["DEFAULT_FROM_EMAIL"] = "votre@gmail.com"
# os.environ["CONTACT_NOTIFICATION_EMAIL"] = "sagara@me-tech-sarl.com"

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
