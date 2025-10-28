from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('\produtos.html',views.produtos, name='produtos'),
]
    