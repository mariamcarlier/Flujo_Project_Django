from django.db import models


class Coleccion(models.Model):
    """Agrupa piezas de joyería por colección o temporada."""

    nombre = models.CharField(max_length=100, unique=True)
    temporada = models.CharField(max_length=80, blank=True)
    activa = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Colección'
        verbose_name_plural = 'Colecciones'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    """Representa una joya (por ejemplo, un anillo) del catálogo."""

    coleccion = models.ForeignKey(
        Coleccion,
        on_delete=models.PROTECT,
        related_name='productos',
    )
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    imagen_url = models.URLField(blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['nombre']

    def __str__(self):
        return f'{self.nombre} (${self.precio})'
