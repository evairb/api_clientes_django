from django.urls import path, include
from rest_framework import routers
from clientes import views


app_name = 'clientes'

router = routers.DefaultRouter()

router.register('clientes', views.ClienteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
