from django.contrib import admin
from .models import Category, Food

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'icon')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_veg', 'is_available', 'is_popular', 'created_at')
    list_filter = ('category', 'is_veg', 'is_available', 'is_popular')
    search_fields = ('name', 'description')
    list_editable = ('price', 'is_available', 'is_popular')
    prepopulated_fields = {'slug': ('name',)}
