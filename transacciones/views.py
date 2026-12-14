from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import JoyasForm
from .models import JoyasPerdidas

def lista(request):
    joyas = JoyasPerdidas.objects.filter(estado=True).order_by('-fecha','nombre')
    return render(request, 'transacciones/lista.html', {'joyas': joyas})

def joya_detalle(request, pk):
    joya = get_object_or_404(JoyasPerdidas, pk=pk)
    return render(request, 'transacciones/detalle.html' , {'joya':joya})

def joya_crear(request):
    if request.method == 'POST':
        form = JoyasForm(request.POST)
        if form.is_valid():
            joya = form.save()
            messages.success(request, f'"{joya.nombre}" se guardó correctamente.')
            return redirect('transacciones:joya_detalle', pk=joya.pk)
    else:  
        form = JoyasForm()
    return render(request, 'transacciones/form.html', {'form': form})  


def joya_editar(request, pk):
    joya = get_object_or_404(JoyasPerdidas, pk=pk)
    if request.method == 'POST':
        form = JoyasForm(request.POST, instance=joya)
        if form.is_valid():
            joya = form.save()
            messages.success(request, f'"{joya.nombre}" se actualizó correctamente.')
            return redirect('transacciones:joya_detalle', pk=joya.pk)
    else:  # <-- Alineado con "if request.method == 'POST':"
        form = JoyasForm(instance=joya)
    return render(request, 'transacciones/form.html', {'form': form, 'joya': joya})  # <-- A 4 espacios

def joya_eliminar(request, pk):
    joya = get_object_or_404(JoyasPerdidas, pk=pk)
    if request.method == 'POST':
        joya.delete()
        messages.success(request, f'"{joya.nombre}" se eliminó correctamente.')
        return redirect('transacciones:lista')
    return render(request, 'transacciones/confirmar_eliminar.html', {'joya': joya})