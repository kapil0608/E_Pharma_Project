
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from medicines.models import Medicine
from .models import CartItem

# Create your views here.

@login_required
def add_to_cart(request, medicine_id):

    medicine = get_object_or_404(Medicine, id=medicine_id)
    if medicine.stock <= 0:
        return redirect('medicine_detail', id=medicine.id)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, medicine=medicine)
    if created:
        cart_item.quantity = 1
    else:
        if cart_item.quantity < medicine.stock:
            cart_item.quantity += 1
    cart_item.save()
    return redirect('cart')

@login_required
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = 0
    for item in cart_items:
        total += item.total_price()

    return render(request, 'cart/cart.html', {'cart_items': cart_items,'total': total})

@login_required
def increase_quantity(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user
    )
    if cart_item.quantity < cart_item.medicine.stock:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart')

@login_required
def decrease_quantity(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart')

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem,id=item_id,user=request.user)
    cart_item.delete()
    return redirect('cart')