from django.urls import path
from MeuApp import views

# registrat as urls do App

# Qual url correponde a cada view '' = home do site
urlpatterns = [
    path('',views.home, name='name'),
    path('cantato/', views.contato, name='contato'),
    path('produto/', views.exibir_produtos, name='produtos')
]
