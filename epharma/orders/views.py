
from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from .models import Order, OrderItem
from cart.models import CartItem
from accounts.models import Address

# Create your views here.

@login_required
def checkout(request):

    cart_items = CartItem.objects.filter(user=request.user)
    if not cart_items.exists():
        return redirect('cart')

    addresses = Address.objects.filter(user=request.user)
    total = 0
    for item in cart_items:
        total += item.total_price()
    if request.method == 'POST':
        address_id = request.POST.get('address')
        try:
            address = Address.objects.get(id=address_id, user=request.user)
        except Address.DoesNotExist:
            messages.error(request, 'Please select a valid address.')
            return redirect('checkout')
        with transaction.atomic():
            for item in cart_items:
                if item.quantity > item.medicine.stock:
                    messages.error(request,
                        f'Only {item.medicine.stock} '
                        f'{item.medicine.name} available.')
                    return redirect('cart')

            order = Order.objects.create(user=request.user, address=address, total_amount=total)
            for item in cart_items:
                OrderItem.objects.create(order=order, medicine=item.medicine, quantity=item.quantity, price=item.medicine.price)
                item.medicine.stock -= item.quantity
                item.medicine.save()
            cart_items.delete()

        return redirect('order_success', order_id=order.id)
    return render(request, 'orders/checkout.html',
        {
        'cart_items': cart_items,
        'addresses': addresses,
        'total': total
        }
        )

@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    return render(request, 'orders/order_success.html',
        {
            'order': order
        }
        )