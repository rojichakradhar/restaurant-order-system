from decimal import Decimal

from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404

from .models import Order, OrderItem
from customers.models import Customer
from foods.models import Food


def order_list(request):

    orders = Order.objects.all().order_by('-order_date')

    return render(
        request,
        'orders/order_list.html',
        {'orders': orders}
    )


def order_add(request):

    customers = Customer.objects.all()
    foods = Food.objects.all()

    if request.method == 'POST':

        customer_id = request.POST.get('customer')
        food_ids = request.POST.getlist('food')
        quantities = request.POST.getlist('quantity')
        payment_status = request.POST.get('payment_status', 'Unpaid')

        if not customer_id:
            return render(
                request,
                'orders/order_form.html',
                {
                    'customers': customers,
                    'foods': foods,
                    'error': 'Please select a customer.'
                }
            )

        customer = get_object_or_404(
            Customer,
            id=customer_id
        )

        selected_items = []
        total = Decimal('0.00')

        for food_id, quantity in zip(food_ids, quantities):

            if not food_id:
                continue

            try:
                quantity = int(quantity)
            except (TypeError, ValueError):
                continue

            if quantity <= 0:
                continue

            food = get_object_or_404(
                Food,
                id=food_id
            )

            subtotal = food.price * quantity

            selected_items.append(
                {
                    'food': food,
                    'quantity': quantity,
                    'price': food.price,
                    'subtotal': subtotal
                }
            )

            total += subtotal

        if not selected_items:

            return render(
                request,
                'orders/order_form.html',
                {
                    'customers': customers,
                    'foods': foods,
                    'error': 'Please add at least one food item.'
                }
            )

        with transaction.atomic():

            order = Order.objects.create(
                customer=customer,
                total=total,
                payment_status=payment_status
            )

            for item in selected_items:

                OrderItem.objects.create(
                    order=order,
                    food=item['food'],
                    quantity=item['quantity'],
                    price=item['price'],
                    subtotal=item['subtotal']
                )

        return redirect(
            'order_detail',
            id=order.id
        )

    return render(
        request,
        'orders/order_form.html',
        {
            'customers': customers,
            'foods': foods
        }
    )


def order_detail(request, id):

    order = get_object_or_404(
        Order,
        id=id
    )

    return render(
        request,
        'orders/order_detail.html',
        {'order': order}
    )


def order_status(request, id):

    order = get_object_or_404(
        Order,
        id=id
    )

    if request.method == 'POST':

        status = request.POST.get('status')

        valid_statuses = [
            choice[0]
            for choice in Order.STATUS_CHOICES
        ]

        if status in valid_statuses:

            order.status = status
            order.save()

        return redirect(
            'order_detail',
            id=order.id
        )

    return render(
        request,
        'orders/order_status.html',
        {
            'order': order,
            'statuses': Order.STATUS_CHOICES
        }
    )