from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MetalForm, PiedraForm
from .models import Metal, Piedra


def lista(request):
    """Muestra las piedras y metales registrados con filtro opcional por tipo."""
    piedras = Piedra.objects.filter(activa=True).order_by('tipo', 'nombre')
    metales = Metal.objects.filter(activo=True).order_by('tipo', 'nombre')

    tipo_piedra = request.GET.get('tipo_piedra', '').strip()
    if tipo_piedra in Piedra.Tipo.values:
        piedras = piedras.filter(tipo=tipo_piedra)

    tipo_metal = request.GET.get('tipo_metal', '').strip()
    if tipo_metal in Metal.Tipo.values:
        metales = metales.filter(tipo=tipo_metal)

    contexto = {
        'piedras': piedras,
        'metales': metales,
        'tipos_piedra': Piedra.Tipo.choices,
        'tipos_metal': Metal.Tipo.choices,
        'tipo_piedra_activo': tipo_piedra,
        'tipo_metal_activo': tipo_metal,
    }
    return render(request, 'materiales/lista.html', contexto)


# --- CRUD de Piedra ---

def piedra_detalle(request, pk):
    """Muestra la ficha de una piedra específica."""
    piedra = get_object_or_404(Piedra, pk=pk)
    contexto = {
        'material': piedra,
        'etiqueta': 'Piedra',
        'esta_activo': piedra.activa,
        'url_editar': 'materiales:piedra_editar',
        'url_eliminar': 'materiales:piedra_eliminar',
    }
    return render(request, 'materiales/detalle.html', contexto)


def piedra_crear(request):
    """Crea una nueva piedra manejando GET y POST."""
    if request.method == 'POST':
        form = PiedraForm(request.POST)
        if form.is_valid():
            piedra = form.save()
            messages.success(
                request,
                f'La piedra "{piedra.nombre}" se guardó correctamente.',
            )
            return redirect('materiales:piedra_detalle', pk=piedra.pk)
        messages.error(request, 'Revisa los campos del formulario de piedra.')
    else:
        form = PiedraForm()

    return render(
        request,
        'materiales/form.html',
        {'form': form, 'etiqueta': 'Piedra', 'modo_edicion': False},
    )


def piedra_editar(request, pk):
    """Actualiza una piedra existente usando instance=piedra."""
    piedra = get_object_or_404(Piedra, pk=pk)
    if request.method == 'POST':
        form = PiedraForm(request.POST, instance=piedra)
        if form.is_valid():
            piedra = form.save()
            messages.success(
                request,
                f'La piedra "{piedra.nombre}" se actualizó correctamente.',
            )
            return redirect('materiales:piedra_detalle', pk=piedra.pk)
        messages.error(request, 'Revisa los campos antes de guardar los cambios.')
    else:
        form = PiedraForm(instance=piedra)

    return render(
        request,
        'materiales/form.html',
        {
            'form': form,
            'material': piedra,
            'etiqueta': 'Piedra',
            'modo_edicion': True,
            'url_detalle': 'materiales:piedra_detalle',
        },
    )


def piedra_eliminar(request, pk):
    """Confirma en GET y elimina la piedra solo en POST."""
    piedra = get_object_or_404(Piedra, pk=pk)
    if request.method == 'POST':
        nombre = piedra.nombre
        piedra.delete()
        messages.success(request, f'La piedra "{nombre}" se eliminó correctamente.')
        return redirect('materiales:lista')

    return render(
        request,
        'materiales/confirmar_eliminar.html',
        {
            'material': piedra,
            'etiqueta': 'Piedra',
            'url_detalle': 'materiales:piedra_detalle',
        },
    )


# --- CRUD de Metal ---

def metal_detalle(request, pk):
    """Muestra la ficha de un metal específico."""
    metal = get_object_or_404(Metal, pk=pk)
    contexto = {
        'material': metal,
        'etiqueta': 'Metal',
        'esta_activo': metal.activo,
        'url_editar': 'materiales:metal_editar',
        'url_eliminar': 'materiales:metal_eliminar',
    }
    return render(request, 'materiales/detalle.html', contexto)


def metal_crear(request):
    """Crea un nuevo metal manejando GET y POST."""
    if request.method == 'POST':
        form = MetalForm(request.POST)
        if form.is_valid():
            metal = form.save()
            messages.success(
                request,
                f'El metal "{metal.nombre}" se guardó correctamente.',
            )
            return redirect('materiales:metal_detalle', pk=metal.pk)
        messages.error(request, 'Revisa los campos del formulario de metal.')
    else:
        form = MetalForm()

    return render(
        request,
        'materiales/form.html',
        {'form': form, 'etiqueta': 'Metal', 'modo_edicion': False},
    )


def metal_editar(request, pk):
    """Actualiza un metal existente usando instance=metal."""
    metal = get_object_or_404(Metal, pk=pk)
    if request.method == 'POST':
        form = MetalForm(request.POST, instance=metal)
        if form.is_valid():
            metal = form.save()
            messages.success(
                request,
                f'El metal "{metal.nombre}" se actualizó correctamente.',
            )
            return redirect('materiales:metal_detalle', pk=metal.pk)
        messages.error(request, 'Revisa los campos antes de guardar los cambios.')
    else:
        form = MetalForm(instance=metal)

    return render(
        request,
        'materiales/form.html',
        {
            'form': form,
            'material': metal,
            'etiqueta': 'Metal',
            'modo_edicion': True,
            'url_detalle': 'materiales:metal_detalle',
        },
    )


def metal_eliminar(request, pk):
    """Confirma en GET y elimina el metal solo en POST."""
    metal = get_object_or_404(Metal, pk=pk)
    if request.method == 'POST':
        nombre = metal.nombre
        metal.delete()
        messages.success(request, f'El metal "{nombre}" se eliminó correctamente.')
        return redirect('materiales:lista')

    return render(
        request,
        'materiales/confirmar_eliminar.html',
        {
            'material': metal,
            'etiqueta': 'Metal',
            'url_detalle': 'materiales:metal_detalle',
        },
    )
