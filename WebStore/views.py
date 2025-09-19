import json
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.core.mail import EmailMessage       
from django.template.loader import render_to_string
from django.conf import settings
from rest_framework import serializers, viewsets
from .models import Calificacion, Pedido, Mueble, Material, Usuario
from .forms import NewUserForm, PedidoFormulario, CalificacionFormulario
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.http.response import JsonResponse

# Rest Framework
class UserViewSet(viewsets.ModelViewSet):
    class UserSerializer(serializers.HyperlinkedModelSerializer):
        class Meta:
            model = User
            fields = ['url', 'first_name', 'last_name', 'email', 'username', 'password', 'is_staff']
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
class MuebleViewSet(viewsets.ModelViewSet):
    class MuebleSerializer(serializers.HyperlinkedModelSerializer):
        class Meta:
            model = Mueble
            fields = ['url', 'id', 'nombre', 'color', 'tamano', 'precio', 'imagen', 'material']
    queryset = Mueble.objects.all()
    serializer_class = MuebleSerializer
    
class MaterialViewSet(viewsets.ModelViewSet):
    class MaterialSerializer(serializers.HyperlinkedModelSerializer):
        class Meta:
            model = Material
            fields = ['url', 'nombre', 'tipo']
    queryset = Material.objects.all()
    serializer_class = MaterialSerializer
    
class CalificacionViewSet(viewsets.ModelViewSet):
    class CalificacionSerializer(serializers.HyperlinkedModelSerializer):
        class Meta:
            model = Calificacion
            fields = ['url', 'estrellas', 'comentario', 'mueble']
    queryset = Calificacion.objects.all()
    serializer_class = CalificacionSerializer

class PedidoViewSet(viewsets.ModelViewSet):
    class PedidoSerializer(serializers.HyperlinkedModelSerializer):
        class Meta:
            model = Pedido
            fields = ['url', 'descripcion', 'cantidad', 'cliente', 'mueble']
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer
    
class UsuarioViewSet(viewsets.ModelViewSet):
    class UsuarioSerializer(serializers.HyperlinkedModelSerializer):
        class Meta:
            model = Usuario
            fields = ['url', 'user_id', 'first_name', 'last_name', 'email', 'username', 'password']
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer    

# Vistas
def pedido(request):
    pf = PedidoFormulario(request.POST or None)
    if request.method == 'POST':
        if pf.is_valid():
            datos = pf.cleaned_data
            p = Pedido()
            p.descripcion = datos.get("descripcion")
            p.cliente = datos.get("cliente")
            p.mueble = datos.get("mueble")
            p.cantidad = datos.get("cantidad")
            p.save()
    return redirect(home_view)

def calificar(request):
    pf = CalificacionFormulario(request.POST or None)
    if request.method == 'POST':
        if pf.is_valid():
            datos = pf.cleaned_data
            p = Calificacion()
            p.estrellas = datos.get("estrellas")
            p.comentario = datos.get("comentario")
            p.mueble = datos.get("mueble")
            p.save()
    return redirect(home_view)

def home_view(request):
    cf = CalificacionFormulario(request.POST or None)
    pf = PedidoFormulario(request.POST or None)
    template_name = "home.html"
    #objets.all me trae todos mis datos registrados.
    muebles = Mueble.objects.all()
    context = { 'muebles': muebles, "formC": cf, "formP": pf }
    return render(request, template_name, context)

def buscar_mueble(request):
    template_name = "home.html"
    #busqueda me trae lo que tengo en mi caja del buscador a trave del nombre
    busqueda = request.GET["buscar"]
    #object.filter me trae uno en especifico
    mueble = Mueble.objects.filter(nombre__icontains=busqueda)
    context = { 'muebles': mueble
                }
    return render(request, template_name, context)

# Login y Register
def register_request(request):
    if request.method == "POST":
        form = NewUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            p = Usuario()
            p.user_id = user.id
            p.first_name = user.first_name
            p.last_name = user.last_name
            p.email = user.email
            p.username = user.username
            p.password = request.POST['password2']
            p.save()
            
            login(request, user)
            messages.success(request, "Registro exitoso." )
            return redirect("home")
        else:
            messages.error(request, "Registro fallido. Información inválida.")
    form = NewUserForm()
    return render (request, template_name="register.html", context={"register_form":form})

def login_request(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"Has iniciado sesión como {username}.")
                return redirect("home")
            else:
                messages.error(request,"Usuario y/o contraseña inválidos.")
        else:
            messages.error(request,"Usuario y/o contraseña inválidos.")
    form = AuthenticationForm()
    return render(request, template_name="login.html", context={"login_form":form})

def logout_request(request):
	logout(request)
	messages.info(request, "Has cerrado sesión correctamente.") 
	return redirect("login")

def pedido_view(request):
    if request.method == "POST":
        username = request.POST['username']
        cantidad = request.POST['cantidad']
        descripcion = request.POST['descripcion']
        cliente_id = request.POST['cliente']
        mueble_id = request.POST['mueble']
        mueble = list(Mueble.objects.filter(id=mueble_id).values())[0].get('nombre')
        subject = 'Pedido de Mueble'
        
        p = Pedido()
        p.cantidad = cantidad
        p.descripcion = descripcion
        p.cliente_id = cliente_id
        p.mueble_id = mueble_id
        p.save()

        template = render_to_string('email_template.html', {
            'username': username,
            'cantidad': cantidad,
            'mueble': mueble,
            'descripcion': descripcion
        })

        email = EmailMessage(
            subject,
            template,
            settings.EMAIL_HOST_USER,
            ['jahirromansanchez@gmail.com', 'anthony.luzuriaga@unl.edu.ec']
        )

        email.fail_silently = False
        email.send()

        messages.success(request, 'Se ha enviado tu correo')
        return redirect('pedido_correo')
    data = Mueble.objects.all
    context = {
        "all": data,
    }
    
    return render(request, "pedido.html", context)

# Api movil
class UserView(View):

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, id=0):
        if (id > 0):
            usuarios = list(Usuario.objects.filter(id=id).values())
            if len(usuarios) == 1:
                usuario = usuarios[0]
                datos = {'usuario': usuario}
            else:
                datos = {'message': "Usuarios not found..."}
            return JsonResponse(datos)
        else:
            usuarios = list(Usuario.objects.values())
            if len(usuarios) > 0:
                datos = {'usuarios': usuarios}
            else:
                datos = {'message': "Usuarios not found..."}
            return JsonResponse(datos)
    
class MuebleView(View):

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, id=0):
        if (id > 0):
            muebles = list(Mueble.objects.filter(id=id).values())
            if len(muebles) == 1:
                mueble = muebles[0]
                datos = {'mueble': mueble}
            else:
                datos = {'message': "Mueble not found..."}
            return JsonResponse(datos)
        else:
            muebles = list(Mueble.objects.values())
            if len(muebles) > 0:
                datos = {'muebles': muebles}
            else:
                datos = {'message': "Mueble not found..."}
            return JsonResponse(datos)
    
class PedidoView(View):

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)
    
    def post(self, request):
        jd = json.loads(request.body)
        Pedido.objects.create(descripcion=jd['descripcion'], cantidad=jd['cantidad'], cliente_id=jd['cliente'], mueble_id=jd['mueble'])
        datos = {'message': "Sucess"}
        
        # subject = 'Pedido de Mueble (Móvil)'
        # mueble = list(Mueble.objects.filter(id=jd['mueble']).values())[0].get('nombre')
        # username = list(Mueble.objects.filter(id=jd['cliente']).values())[0].get('username')
        # template = render_to_string('email_template.html', {
        #     'username': username,
        #     'cantidad': jd['cantidad'],
        #     'mueble': mueble,
        #     'descripcion': jd['descripcion']
        # })

        # email = EmailMessage(
        #     subject,
        #     template,
        #     settings.EMAIL_HOST_USER,
        #     ['jahirromansanchez@gmail.com']
        # )

        # email.fail_silently = False
        # email.send()
        
        return JsonResponse(datos)