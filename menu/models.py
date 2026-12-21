from django.db import models
from django.utils.text import slugify

from core.utils import resolve_model_image_url

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True, null=True)
    icon = models.CharField(max_length=50, default='bi-cup-hot', help_text="Bootstrap icon class, e.g. bi-sun, bi-egg-fried")

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Food(models.Model):
    CATEGORY_CHOICES = (
        ('Breakfast', 'Breakfast'),
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
    )

    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='foods')
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='food/', blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Direct image URL (e.g. Unsplash) if no file uploaded")
    is_veg = models.BooleanField(default=True, verbose_name="Is Vegetarian?")
    is_available = models.BooleanField(default=True, verbose_name="Is Available?")
    is_popular = models.BooleanField(default=False, verbose_name="Feature in Popular Dishes?")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Food.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_image_url(self):
        """Return uploaded media URL, matching local static dish image, external URL, or fallback."""
        return resolve_model_image_url(
            self.image,
            self.image_url,
            "food",
            "images/food/photo-1546069901-ba9599a7e63c.jpg",
        )

    def __str__(self):
        return f"{self.name} (Rs. {self.price})"
