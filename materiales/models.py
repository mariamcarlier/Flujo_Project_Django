from django.db import models


class Piedra(models.Model):
    """Catálogo de piedras preciosas y semipreciosas."""

    class Tipo(models.TextChoices):
        PRECIOSA = "PRE", "Preciosa"
        SEMIPRECIOSA = "SEM", "Semipreciosa"

    nombre = models.CharField(max_length=60, unique=True)
    tipo = models.CharField(
        max_length=3,
        choices=Tipo.choices,
        default=Tipo.PRECIOSA,
    )
    descripcion = models.TextField(blank=True)
    activa = models.BooleanField(default=True)

    class Meta:
        verbose_name = "piedra"
        verbose_name_plural = "piedras"
        ordering = ["tipo", "nombre"]

    def __str__(self):
        return self.nombre


class Metal(models.Model):
    """Catálogo de metales (oro, plata, fantasía)."""

    class Tipo(models.TextChoices):
        ORO = "ORO", "Oro"
        PLATA = "PLA", "Plata"
        FANTASIA = "FAN", "Fantasía"

    tipo = models.CharField(
        max_length=3,
        choices=Tipo.choices,
        default=Tipo.ORO,
        unique=True,
    )
    descripcion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "metal"
        verbose_name_plural = "metales"
        ordering = ["tipo"]

    def __str__(self):
        return self.get_tipo_display()