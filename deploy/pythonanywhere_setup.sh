#!/bin/bash
# À exécuter sur PythonAnywhere (Bash console), dans le dossier du projet :
#   cd ~/site_entreprise && bash deploy/pythonanywhere_setup.sh

set -e

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input

echo ""
echo "=== Prochaines étapes manuelles (onglet Web) ==="
echo "Static files : URL /static/ → /home/Goldfield/site_entreprise/staticfiles"
echo "WSGI : coller le contenu de deploy/pythonanywhere_wsgi_Goldfield.py"
echo "python manage.py createsuperuser  (si pas encore fait)"
echo "Puis : Web → Reload"
