from django import forms
from .models import ProfilEtudiant

class DiagnosticForm(forms.ModelForm):
    class Meta:
        model = ProfilEtudiant
        fields = ['nom', 'filiere', 'centres_interet']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom complet'}),
            'filiere': forms.Select(attrs={'class': 'form-control'}),
            'centres_interet': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Ex: IA, Robotique...'}),
        }