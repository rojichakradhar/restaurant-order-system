from django.urls import path
from . import views


urlpatterns = [
    path('', views.food_list, name='food_list'),
    path('add/', views.food_add, name='food_add'),
    path('edit/<int:id>/', views.food_edit, name='food_edit'),
    path('delete/<int:id>/', views.food_delete, name='food_delete'),
]