from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Category, Food

def menu_view(request):
    categories = Category.objects.all()
    selected_category = request.GET.get('category', 'all')
    search_query = request.GET.get('q', '').strip()
    veg_filter = request.GET.get('veg', '')

    foods = Food.objects.filter(is_available=True)

    if selected_category and selected_category != 'all':
        foods = foods.filter(category__name__iexact=selected_category)

    if search_query:
        foods = foods.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    if veg_filter == 'true':
        foods = foods.filter(is_veg=True)
    elif veg_filter == 'false':
        foods = foods.filter(is_veg=False)

    context = {
        'categories': categories,
        'foods': foods,
        'selected_category': selected_category,
        'search_query': search_query,
        'veg_filter': veg_filter,
    }
    return render(request, 'menu/menu.html', context)


def food_detail_view(request, slug):
    food = get_object_or_404(Food, slug=slug, is_available=True)
    related_foods = Food.objects.filter(category=food.category, is_available=True).exclude(id=food.id)[:4]
    return render(request, 'menu/food_detail.html', {'food': food, 'related_foods': related_foods})
