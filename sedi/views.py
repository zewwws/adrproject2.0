from django.shortcuts import render, get_object_or_404
from .models import Sede


def sedi_list(request):
    # Get all Sede objects, ordered by my_order (already in model Meta)
    sedi = Sede.objects.all()
    return render(request, 'sedi.html', {'sedi': sedi})

def sede_detail(request, pk):
    sede = get_object_or_404(Sede, pk=pk)
    return render(request, 'sedi.html', {'sede': sede})
