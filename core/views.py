from django.shortcuts import render
from menu.models import Category, Food
from .models import GalleryImage

def home_view(request):
    # Featured / popular dishes
    popular_dishes = Food.objects.filter(is_popular=True, is_available=True)[:6]
    if not popular_dishes.exists():
        popular_dishes = Food.objects.filter(is_available=True)[:6]

    # Category preview dishes
    breakfast_dishes = Food.objects.filter(category__name__iexact='Breakfast', is_available=True)[:4]
    lunch_dishes = Food.objects.filter(category__name__iexact='Lunch', is_available=True)[:4]
    dinner_dishes = Food.objects.filter(category__name__iexact='Dinner', is_available=True)[:4]

    # Gallery preview (4 images)
    gallery_preview = GalleryImage.objects.all()[:6]

    context = {
        'popular_dishes': popular_dishes,
        'breakfast_dishes': breakfast_dishes,
        'lunch_dishes': lunch_dishes,
        'dinner_dishes': dinner_dishes,
        'gallery_preview': gallery_preview,
    }
    return render(request, 'home.html', context)


def gallery_view(request):
    category_filter = request.GET.get('category', 'all')
    images = GalleryImage.objects.all()
    if category_filter and category_filter != 'all':
        images = images.filter(category__iexact=category_filter)

    categories = [
        ('all', 'All Photos'),
        ('Interior', 'Restaurant Interior'),
        ('Food', 'Food & Dishes'),
        ('Events', 'Events'),
        ('Dining', 'Dining Area'),
        ('Chefs', 'Our Chefs'),
    ]

    context = {
        'images': images,
        'categories': categories,
        'selected_category': category_filter,
    }
    return render(request, 'core/gallery.html', context)


def about_view(request):
    return render(request, 'core/about.html')
