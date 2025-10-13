from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=150)
    face_encoding = models.BinaryField()  # on stocke ici bytes de numpy array
    image = models.ImageField(upload_to='faces/', null=True, blank=True)  # sauvegarde photo (optionnel)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Visit(models.Model):
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='visits')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.person.name} @ {self.timestamp}"
