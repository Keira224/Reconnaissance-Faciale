from django.db import models
from django.contrib.auth.models import AbstractUser

class AdminUser(AbstractUser):
    # Optionnel: ajouter des champs spécifiques si besoin
    pass

class User(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20)
    photo = models.ImageField(upload_to="photos/")
    encoding_vector = models.BinaryField()  # Stocker le vecteur facial encodé

    def __str__(self):
        return f"{self.nom} {self.prenom}"

class RecognitionLog(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    date_heure = models.DateTimeField(auto_now_add=True)
    resultat = models.CharField(max_length=30)
    image_capture = models.ImageField(upload_to="captures/")

    def __str__(self):
        return f"{self.resultat} - {self.date_heure}"