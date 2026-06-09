#!/bin/bash
# À exécuter sur PythonAnywhere (Bash console), dans le dossier du projet :
#   cd ~/site_entreprise && bash deploy/pythonanywhere_setup.sh

set -e

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input

echo ""
echo "=== Prochaine étape manuelle ==="
echo "python manage.py createsuperuser"
echo "Puis : Web → Reload"
