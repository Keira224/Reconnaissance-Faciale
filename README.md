# Reconnaissance-Faciale

Mini-projet Django de démonstration pour reconnaissance faciale (prototype).

Prerequis:
- Python 3.10+ recommandé
- Windows PowerShell (instructions ci-dessous)

Installation (PowerShell):

```powershell
# Créer et activer un virtualenv
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Appliquer migrations
python manage.py migrate

# Créer un superuser
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver
```

Usage:
- Accéder à http://127.0.0.1:8000/ pour la page d'accueil
- /register/ pour enregistrer une personne (nom + photo)
- /recognize/ pour uploader une image et tester la reconnaissance (prototype utilisant OpenCV LBPH)

Notes:
- Il s'agit d'un prototype minimal. La reconnaissance utilise LBPH et suppose que l'image contient le visage centré. Pour un usage réel, ajoutez une détection de visage (Haar cascade ou dnn) et améliorez la gestion des encodages.
