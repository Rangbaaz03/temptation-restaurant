from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.models import Cart
from .models import Order, OrderItem
from .forms import CheckoutForm
from decimal import Decimal

@login_required(login_url='login')
def checkout_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.select_related('food').all()

    if not items.exists():
        messages.warning(request, "Your cart is empty! Please add some delicious items first.")
        return redirect('menu')

    subtotal = cart.total_price
    delivery_fee = Decimal('0.00') if (subtotal >= Decimal('500.00') or subtotal == 0) else Decimal('40.00')
    tax = round(subtotal * Decimal('0.05'), 2)
    grand_total = subtotal + delivery_fee + tax

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total_amount = grand_total

            # Check payment method
            payment_method = form.cleaned_data.get('payment_method')
            if payment_method == 'COD':
                order.payment_status = 'Pending'
                order.order_status = 'Preparing'
            else:
                # Online payment (UPI, Card, Net Banking) simulation
                order.payment_status = 'Paid'
                order.order_status = 'Preparing'

            order.save()

            # Create OrderItems
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    food=item.food,
                    food_name=item.food.name,
                    quantity=item.quantity,
                    price=item.food.price
                )

            # Clear cart
            cart.items.all().delete()

            messages.success(request, "Your Order Has Been Placed Successfully!")
            return redirect('order_success', order_id=order.order_id)
        else:
            messages.error(request, "Please check your delivery information.")
    else:
        # Prepopulate with user data
        initial_data = {
            'name': f"{request.user.first_name} {request.user.last_name}".strip() or request.user.username,
            'email': request.user.email,
        }
        form = CheckoutForm(initial=initial_data)

    context = {
        'form': form,
        'cart': cart,
        'items': items,
        'subtotal': subtotal,
        'delivery_fee': delivery_fee,
        'tax': tax,
        'grand_total': grand_total,
    }
    return render(request, 'orders/checkout.html', context)


@login_required(login_url='login')
def order_success_view(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, user=request.user)
    return render(request, 'orders/order_success.html', {'order': order})


@login_required(login_url='login')
def my_orders_view(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items').order_by('-created_at')
    return render(request, 'orders/my_orders.html', {'orders': orders})


@login_required(login_url='login')
def order_detail_view(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})
