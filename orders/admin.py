from django.contrib import admin
#from .models import Order, OrderItem

#admin.site.register(Order)
#admin.site.register(OrderItem)


from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline]


#@admin.register(OrderItem)
#class OrderItemAdmin(admin.ModelAdmin):
 #   list_display = ('order', 'food', 'quantity', 'price', 'subtotal')