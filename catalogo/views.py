from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProductoForm
from .models import Coleccion, Producto


def lista(request):
    """Muestra el catálogo de productos activos con filtro opcional por colección."""
    colecciones = Coleccion.objects.filter(activa=True).order_by('nombre')
    productos = (
        Producto.objects.filter(activo=True)
        .select_related('coleccion')
        .order_by('nombre')
    )

    coleccion_id = request.GET.get('coleccion')
    coleccion_activa = None
    if coleccion_id and coleccion_id.isdigit():
        coleccion_activa = Coleccion.objects.filter(
            pk=int(coleccion_id), activa=True
        ).first()
        if coleccion_activa:
            productos = productos.filter(coleccion=coleccion_activa)

    contexto = {
        'productos': productos,
        'colecciones': colecciones,
        'coleccion_activa': coleccion_activa,
        'total_productos': productos.count(),
    }
    return render(request, 'catalogo/lista.html', contexto)


def detalle(request, pk):
    """Muestra la ficha completa de un producto específico por su clave primaria."""
    producto = get_object_or_404(
        Producto.objects.select_related('coleccion'),
        pk=pk,
        activo=True,
    )
    relacionados = (
        Producto.objects.filter(coleccion=producto.coleccion, activo=True)
        .exclude(pk=producto.pk)
        .select_related('coleccion')
        .order_by('nombre')[:3]
    )

    contexto = {
        'producto': producto,
        'relacionados': relacionados,
    }
    return render(request, 'catalogo/detalle.html', contexto)


def crear(request):
    """Permite registrar un nuevo producto manejando peticiones GET y POST."""
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            messages.success(
                request,
                f'La joya "{producto.nombre}" se guardó correctamente.',
            )
            if producto.activo:
                return redirect('catalogo:detalle', pk=producto.pk)
            return redirect('catalogo:lista')
        messages.error(
            request,
            'Revisa los campos del formulario antes de continuar.',
        )
    else:
        form = ProductoForm()

    return render(
        request,
        'catalogo/form.html',
        {'form': form, 'modo_edicion': False},
    )


def editar(request, pk):
    """Actualiza un producto existente pasando instance=producto al formulario."""
    producto = get_object_or_404(
        Producto.objects.select_related('coleccion'),
        pk=pk,
    )
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            producto = form.save()
            messages.success(
                request,
                f'La joya "{producto.nombre}" se actualizó correctamente.',
            )
            if producto.activo:
                return redirect('catalogo:detalle', pk=producto.pk)
            return redirect('catalogo:lista')
        messages.error(
            request,
            'Revisa los campos del formulario antes de guardar los cambios.',
        )
    else:
        form = ProductoForm(instance=producto)

    return render(
        request,
        'catalogo/form.html',
        {'form': form, 'producto': producto, 'modo_edicion': True},
    )


def eliminar(request, pk):
    """Muestra confirmación en GET y elimina el producto solo cuando llega un POST."""
    producto = get_object_or_404(
        Producto.objects.select_related('coleccion'),
        pk=pk,
    )
    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(
            request,
            f'La joya "{nombre}" se eliminó del catálogo.',
        )
        return redirect('catalogo:lista')

    return render(
        request,
        'catalogo/confirmar_eliminar.html',
        {'producto': producto},
    )
