from django.db import models
from django.core.validators import MinValueValidator
# Create your models here.

class CategoriaProducto(models.Model):
    nombre_categoria= models.CharField(max_length=50)
    descripcion= models.TextField(max_length=200, blank=True)

    def __str__(self):
        return self.nombre_categoria

class Producto(models.Model):
    nombre_producto= models.CharField(max_length=50)

    precio= models.DecimalField(
        max_digits=7,
        decimal_places=2,
        validators=[MinValueValidator(0)]
        )
    
    imagen= models.ImageField(
    upload_to="productos/",
    blank=True,
    null=True,
    )

    descripcion= models.TextField(max_length=200, blank=True)

    categoria= models.ForeignKey(
        CategoriaProducto,
        on_delete=models.PROTECT,
        related_name='productos')
    stock_actual= models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.nombre_producto