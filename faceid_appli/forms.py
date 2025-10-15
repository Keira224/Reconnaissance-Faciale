from django import forms
from .models import Person


class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ['name', 'image']


class RecognizeForm(forms.Form):
    image = forms.ImageField()
