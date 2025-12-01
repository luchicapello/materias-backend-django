from django.db import models


class Subject(models.Model):
    
    name = models.CharField(max_length=100)
    isAprobado = models.BooleanField(default=False)
    isFinalAprobado = models.BooleanField(default=False)
    cuandoVence = models.CharField(max_length=100, null=True, blank=True)
    isCorrelativasAprobadas = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
