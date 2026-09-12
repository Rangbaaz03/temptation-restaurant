from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from menu.models import Food
from .models import Cart, CartItem
from decimal import Decimal

@login_required(login_url='login')
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.select_related('food').all()
    
    subtotal = cart.total_price
    # Delivery fee logic: Free delivery over ₹500, else ₹40
    delivery_fee = Decimal('0.00') if (subtotal >= Decimal('500.00') or subtotal == 0) else Decimal('40.00')
    tax = round(subtotal * Decimal('0.05'), 2) # 5% GST on restaurant food
    grand_total = subtotal + delivery_fee + tax

    context = {
        'cart': cart,
        'items': items,
        'subtotal': subtotal,
        'delivery_fee': delivery_fee,
        'tax': tax,
        'grand_total': grand_total,
    }
    return render(request, 'cart/cart.html', context)


@login_required(login_url='login')
def add_to_cart(request, food_id):
    food = get_object_or_404(Food, id=food_id, is_available=True)
    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item, item_created = CartItem.objects.get_or_create(cart=cart, food=food)
    if not item_created:
        cart_item.quantity += 1
        cart_item.save()
        messages.success(request, f"Updated quantity for {food.name} in your cart.")
    else:
        messages.success(request, f"Added {food.name} to your cart!")

    # Check if request is AJAX
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'status': 'success',
            'message': f"{food.name} added to cart!",
            'total_items': cart.total_items,
            'total_price': float(cart.total_price),
        })

    next_url = request.META.get('HTTP_REFERER') or 'menu'
    return redirect(next_url)


@login_required(login_url='login')
def update_cart_item(request, item_id, action):
    cart = get_object_or_404(Cart, user=request.user)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)

    if action == 'increase':
        cart_item.quantity += 1
        cart_item.save()
        messages.success(request, f"Increased {cart_item.food.name} quantity.")
    elif action == 'decrease':
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
            messages.info(request, f"Decreased {cart_item.food.name} quantity.")
        else:
            cart_item.delete()
            messages.warning(request, f"Removed {cart_item.food.name} from your cart.")
    
    return redirect('cart')


@login_required(login_url='login')
def remove_from_cart(request, item_id):
    cart = get_object_or_404(Cart, user=request.user)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    name = cart_item.food.name
    cart_item.delete()
    messages.info(request, f"Removed {name} from your cart.")
    return redirect('cart')


@login_required(login_url='login')
def clear_cart(request):
    cart = get_object_or_404(Cart, user=request.user)
    cart.items.all().delete()
    messages.info(request, "Your cart has been cleared.")
    return redirect('cart')
