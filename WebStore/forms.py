from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Pedido, Calificacion


class PedidoFormulario(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["descripcion", "cliente", "mueble", "cantidad"]


class CalificacionFormulario(forms.ModelForm):
    class Meta:
        model = Calificacion
        fields = ["estrellas", "comentario", "mueble"]

class NewUserForm(UserCreationForm):
    email = forms.EmailField(label='Dirección de correo electrónico',required=True)
    first_name = forms.CharField(label='Nombre',max_length=20, required=False)
    last_name = forms.CharField(label='Apellidos',max_length=20, required=False)
    
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "username", "password1", "password2")

    def save(self, commit=True):
        user = super(NewUserForm, self).save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user