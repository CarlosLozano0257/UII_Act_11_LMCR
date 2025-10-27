from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre_producto', 'categoria', 'precio', 'stock', 'descripcion', 'imagen_producto', 'id_proveedor']