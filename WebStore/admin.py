from django.contrib import admin
from .models import Mueble, Pedido, Calificacion, Material, Usuario

@admin.register(Mueble)
class MuebleAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'color', 'tamano', 'precio')
    search_fields = ('nombre',)
    
@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo',)
    search_fields = ('nombre',)
    
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'fecha', 'cantidad', 'mueble',)
    search_fields = ('nombre',)

@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'estrellas', 'mueble',)
    search_fields = ('nombre',)
    
@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name',)
    search_fields = ('username',)