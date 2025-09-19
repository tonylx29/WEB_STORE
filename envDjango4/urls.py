"""envDjango4 URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from WebStore.views import register_request, login_request, logout_request, home_view, buscar_mueble, pedido, calificar
from WebStore.views import UserViewSet, MuebleViewSet, MaterialViewSet, CalificacionViewSet, PedidoViewSet, pedido_view
from WebStore.views import UserView, MuebleView, PedidoView, UsuarioViewSet
from django.conf import settings
from django.conf.urls.static import static

router = routers.DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'usuario', UsuarioViewSet)
router.register(r'mueble', MuebleViewSet)
router.register(r'material', MaterialViewSet)
router.register(r'calificacion', CalificacionViewSet)
router.register(r'pedido', PedidoViewSet)

urlpatterns = [
    path('', home_view, name='home'),
    path("login/", login_request, name="login"),
    path("register/", register_request, name="register"),
    path("logout/", logout_request, name= "logout"),
    path('rest/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    path('admin/', admin.site.urls),
    path('buscar/', buscar_mueble, name ="buscar"),
    path('pedido/', pedido, name='pedido'),
    path('calificar/', calificar, name='calificar'),
    path('pedido/correo', pedido_view, name ="pedido_correo"),
    # Urls Rest API
    path('user/rest', UserView.as_view(), name='user_list'),
    path('user/rest/', UserView.as_view(), name='user_list'),
    path('user/rest/<int:id>', UserView.as_view(), name='user_list'),
    path('mueble/rest', MuebleView.as_view(), name='mueble_list'),
    path('mueble/rest/', MuebleView.as_view(), name='mueble_list'),
    path('mueble/rest/<int:id>', MuebleView.as_view(), name='mueble_list'),
    path('pedido/rest', PedidoView.as_view(), name='pedido_list'),
    path('pedido/rest/', PedidoView.as_view(), name='pedido_list'),
    path('pedido/rest/<int:id>', PedidoView.as_view(), name='pedido_list'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
