from django.forms import ModelForm
from django import forms
import models
class ProductoForm(ModelForm):
    class Meta:
        model= models.Producto
        exclude = ["stock_actual"]
        labels= {
            'nombre_producto': 'Nombre del producto',
            'precio': 'precio unitario',
        }

    def clean_nombre_producto(self):
        valor = self.cleaned_data.get("nombre_producto") or ""
        nombre_limpio = " ".join(valor.split())
        if not nombre_limpio:
            raise forms.ValidationError("El campo no debe quedar vacío.")
        return nombre_limpio

class CategoriaProductoForm(ModelForm):
    class Meta:
        model= models.CategoriaProducto
        fields= [ 'nombre_categoria', 'descripcion']
        labels= {
            'nombre_categoria': 'Nombre de categoría',
            'descripcion': 'descripción',
        }

    def clean_nombre_categoria(self):
        valor = self.cleaned_data.get("nombre_categoria") or ""
        nombre_limpio = " ".join(valor.split())
        if not nombre_limpio:
            raise forms.ValidationError("El campo no debe quedar vacío.")
        return nombre_limpio