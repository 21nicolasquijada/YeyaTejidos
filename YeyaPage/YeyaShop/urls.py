from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('diseños/', views.disenos, name='diseños'),
    path('administrador/', views.administrador, name='administrador'),
    path('diseno/<int:diseno_id>/', views.detalle_diseno, name='detalle_diseno'),
]