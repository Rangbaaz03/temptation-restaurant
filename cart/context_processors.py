from .models import Cart

def cart_context(request):
    """
    Context processor to make cart item count and cart object available globally across all templates.
    """
    cart_items_count = 0
    user_cart = None

    if request.user.is_authenticated:
        user_cart = Cart.objects.filter(user=request.user).first()
        if user_cart:
            cart_items_count = user_cart.total_items

    return {
        'cart_items_count': cart_items_count,
        'global_cart': user_cart,
    }
