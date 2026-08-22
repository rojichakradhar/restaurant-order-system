from django.urls import path
from . import views


urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('add/', views.order_add, name='order_add'),
    path('<int:id>/', views.order_detail, name='order_detail'),
    path('<int:id>/status/', views.order_status, name='order_status'),
]