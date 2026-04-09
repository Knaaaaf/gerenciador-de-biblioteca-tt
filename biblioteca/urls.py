from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_livros, name='lista_livros'),
    path('lido/<int:id>/', views.marcar_lido, name='marcar_lido'),
    path('excluir/<int:id>/', views.excluir_livro, name='excluir_livro'),
]