from django.db import models

class ProfilEtudiant(models.Model):
    # Les choix pour la liste déroulante des filières
    CHOIX_FILIERES = [
        ('GINF', 'Génie Informatique'),
        ('GSTR', 'Génie Systèmes et Réseaux'),
        ('GIL', 'Génie Industriel et Logistique'),
        ('GSEA', 'Génie Électronique et Automatique'),
        ('G3EI', 'Génie Éco-Énergétique'),
        ('MECATRONIQUE', 'Mécatronique'),
    ]

    nom = models.CharField(max_length=100, verbose_name="Nom complet")
    filiere = models.CharField(max_length=50, choices=CHOIX_FILIERES, verbose_name="Filière")
    # C'est ici que l'étudiant tape ses mots-clés (ex: Python, Réseaux, IA)
    centres_interet = models.TextField(verbose_name="Centres d'intérêt")
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom
