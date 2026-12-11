from django.db import models


class JoyasPerdidas(models.Model):
    
    class CAUSAS(models.TextChoices):
            DND = "DND", "Daños o Deterioro"
            ERR= "ERR", "Error de cuenta"
            ERP = "ERP", "Error de Proovedor"
            FDC = "FDC" , "Falta de Control"
    
    nombre = models.CharField(max_length=60)
    estado = models.BooleanField(default=True)
    motivo = models.TextField(max_length=60)
    
    causas = models.CharField(
        max_length=3,
        choices= CAUSAS.choices,
        default= CAUSAS.FDC,  
    )
    encargado = models.CharField(max_length=30, verbose_name="empleado encargado")
    sede =models.CharField (max_length=50 , blank=True)
    fecha = models.DateField(auto_now=False , auto_now_add=False)

    class Meta:
        verbose_name = "joya perdida"
        verbose_name_plural = "joyas perdidas"
        ordering = ["motivo", "nombre"]

    def __str__(self):
        return f"{self.motivo}"