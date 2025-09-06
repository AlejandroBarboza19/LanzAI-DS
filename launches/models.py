from django.db import models

# Create your models here.
class Launch(models.Model):
    name = models.CharField(max_length=100)          # Nombre del lanzamiento
    date_utc = models.DateTimeField()                # Fecha y hora UTC del lanzamiento
    success = models.BooleanField(default=False)    # Si fue exitoso o no
    details = models.TextField(blank=True, null=True)  # Información extra (opcional)

    def __str__(self):
        return f"{self.name} - {'Éxito' if self.success else 'Fracaso'}"