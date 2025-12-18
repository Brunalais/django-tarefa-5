from django.urls import path
from .views import cliente_create, cliente_list, cliente_update, cliente_delete

urlpatterns = [
    path('', cliente_list, name='cliente_list'),
    path('novo/', cliente_create, name='cliente_create'),
    path('editar/<int:id>/', cliente_update, name='cliente_update'),
    path('deletar/<int:id>/', cliente_delete, name='cliente_delete'),
]
