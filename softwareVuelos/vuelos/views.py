from django.shortcuts import render, redirect
from django.db.models import Avg
from .forms import formularioVuelo
from .models import vuelo
# Create your views here.


def inicio(request):
    return render(request, 'vuelos/inicio.html')




def registro(request):
    if request.method == 'POST':
        form = formularioVuelo(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista')
    else:
        form = formularioVuelo()
    return render(request, 'vuelos/registro.html', {'form': form})



def lista(request):
    vuelos = vuelo.objects.all().order_by('precio')
    return render(request, 'vuelos/lista.html', {'vuelos': vuelos})



def estadisticas(request):
    total_nacional = vuelo.objects.filter(tipo='Nacional').count()
    total_internacional = vuelo.objects.filter(tipo='Internacional').count()
    promedio_nacional = vuelo.objects.filter(tipo='Nacional').aggregate(Avg('precio'))['precio__avg'] or 0

    context = {
        'total_nacional': total_nacional,
        'total_internacional': total_internacional,
        'promedio_nacional': promedio_nacional
    }
    return render(request, 'vuelos/estadisticas.html', context)
