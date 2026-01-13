from django.shortcuts import render, redirect
from .forms import DiagnosticForm
from .models import ProfilEtudiant

def accueil(request):
    return render(request, 'recommendation/accueil.html')

# J'ai renommé cette fonction 'diagnostic' pour corriger l'erreur AttributeError
def diagnostic(request):
    if request.method == 'POST':
        form = DiagnosticForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('accueil')
    else:
        form = DiagnosticForm()
    return render(request, 'recommendation/diagnostic.html', {'form': form})

def cours(request):
    return render(request, 'recommendation/cours.html')

def projets(request):
    return render(request, 'recommendation/projets.html')
