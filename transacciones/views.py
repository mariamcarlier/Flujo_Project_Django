from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from materiales.forms import PiedraForm

from .forms import JoyasForm
from .models import JoyasPerdidas

def joya_detalle(request, pk):
    
    joyareporte = get_object_or_404(JoyasPerdidas, pk=pk)
    contexto = {
        'nombre': joyareporte,
        'estado': joyareporte.activa,
        'motivo': 'Joya Perdida',
        'url_editar': 'transacciones:joya_editar',
        'url_eliminar': 'transacciones:joya_eliminar',
    }
    return render(request, 'transacciones/detalle.html', contexto)


def joya_crear(request):

    if request.method == 'POST':
        form = JoyasForm(request.POST)
        if form.is_valid():
            joya = form.save()
            messages.success(
                request,
                f'La joya "{joya.nombre}" se guardó correctamente.',
            )
            return redirect('transacciones:joya_detalle', pk=joya.pk)
        messages.error(request, 'Revisa los campos del formulario de joya.')
    else:
        form = JoyasForm()

    return render(
        request,
        'transacciones/form.html',
        {'form': form, 'etiqueta': 'Joya', 'sede': False},
    )


def joya_editar(request, pk):
    joyas_editar = get_object_or_404(JoyasPerdidas, pk=pk)
    if request.method == 'POST':
        form = JoyasForm(request.POST, instance=piedra)
        if form.is_valid():
            piedra = form.save()
            messages.success(
                request,
                f'La joya "{joyas_editar.nombre}" se actualizó correctamente.',
            )
            return redirect('transacciones:joya_detalle', pk=joyas_editar.pk)
        messages.error(request, 'Revisa los campos antes de guardar los cambios.')
    else:
        form = PiedraForm(instance=piedra)

    return render(
        request,
        'transacciones/form.html',
        {
            'form': form,
            'motivo': 'Joya Perdida',
            'estado': joyas_editar.activa,
            'modo_edicion': True,
            'url_detalle': 'transacciones:joya_detalle',
        },
    )
    
def joya_eliminar(request, pk):
    
    joyasreporte = get_object_or_404(JoyasPerdidas, pk=pk)
    if request.method == 'POST':
        nombre = joyasreporte.nombre
        joyasreporte.delete()
        messages.success(request, f'El reporte de la joya "{nombre}" se eliminó correctamente.')
        return redirect('reporte:lista')

    return render(
        request,
        'transaccciones/confirmar_eliminar.html',
        {
            'nombre': joyasreporte,
            'motivo': 'Joya Perdida',
            
        },
    )