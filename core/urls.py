from django.contrib import admin
from django.urls import path
from recommendation import views  # Vérifie bien cette ligne

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.accueil, name='accueil'),
    path('cours/', views.cours, name='cours'),
    path('projets/', views.projets, name='projets'),
    path('diagnostic/', views.diagnostic, name='diagnostic'),
]