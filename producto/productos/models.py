from django.db import models

# Create your models here.
class Producto(models.Model):
   
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    

    categoria = models.ForeignKey('Categoria', on_delete=models.SET_NULL, null=True)
    marca = models.CharField(max_length=100, blank=True)
    
    
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    precio_costo = models.DecimalField(max_digits=10, decimal_places=2, null=True) 
    precio_oferta = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    
    stock = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=5)  
    
    activo = models.BooleanField(default=True)
    destacado = models.BooleanField(default=False)
    
 
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.nombre
    
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    
    def __str__(self):
        return self.nombre