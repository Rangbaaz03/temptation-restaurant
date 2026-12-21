from django.db import models

from .utils import resolve_model_image_url


class GalleryImage(models.Model):
    CATEGORY_CHOICES = (
        ('Interior', 'Restaurant Interior'),
        ('Food', 'Food & Dishes'),
        ('Events', 'Events & Celebrations'),
        ('Dining', 'Dining Area'),
        ('Chefs', 'Our Chefs & Kitchen'),
    )

    title = models.CharField(max_length=150)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Food')
    image = models.ImageField(upload_to='gallery/', blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Direct image URL if file not uploaded")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def get_image_url(self):
        """Return uploaded media URL, matching local static gallery image, external URL, or fallback."""
        return resolve_model_image_url(
            self.image,
            self.image_url,
            "gallery",
            "images/gallery/photo-1517248135467-4c7edcad34c4.avif",
        )

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"
