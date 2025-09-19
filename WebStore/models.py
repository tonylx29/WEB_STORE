from django.db import models
from django.contrib.auth.models import User


class Material(models.Model):
    nombre = models.CharField(max_length=30)
    tipo = models.CharField(max_length=30)
    
    def __str__(self):
        return self.nombre
    
class Mueble(models.Model):
    nombre = models.CharField(max_length=30)
    color = models.CharField(max_length=30)
    tamano = models.CharField(max_length=30)
    precio = models.FloatField()
    imagen = models.ImageField(upload_to = "muebles")
    material = models.ManyToManyField(Material, blank=True)
    
    def __str__(self):
        return self.nombre

class Calificacion(models.Model):
    estrellas = models.FloatField()
    comentario = models.TextField(max_length=200, blank=True)
    mueble = models.ForeignKey(Mueble, on_delete=models.CASCADE)
    
    def __str__(self):
        return "Nro "+str(self.id)
    
class Pedido(models.Model):
    descripcion = models.TextField(max_length=100, blank=True)
    fecha = models.DateTimeField(auto_now=True)
    cantidad = models.IntegerField()
    cliente = models.ForeignKey(User, on_delete=models.CASCADE)
    mueble = models.ForeignKey(Mueble, on_delete=models.CASCADE)

    def __str__(self):
        if (self.cliente.first_name == ""):
            return "Pedido de "+str(self.cliente.username)
        else:
            return "Pedido de "+str(self.cliente.first_name+" "+self.cliente.last_name)
        
class Usuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    first_name = models.CharField(max_length=30, blank=True) 
    last_name = models.CharField(max_length=30, blank=True)
    email = models.EmailField()
    username = models.CharField(max_length=30)
    password = models.CharField(max_length=30)
    
    def __str__(self):
        return self.username