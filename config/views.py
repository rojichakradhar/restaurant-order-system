from django.shortcuts import render

from categories.models import Category
from foods.models import Food
from customers.models import Customer
from orders.models import Order


def home(request):

    context = {
        'category_count': Category.objects.count(),
        'food_count': Food.objects.count(),
        'customer_count': Customer.objects.count(),
        'order_count': Order.objects.count(),
    }

    return render(request, 'home.html', context)