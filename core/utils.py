"""Shared image resolution helpers for TEMPTATION models."""

from pathlib import Path
from urllib.parse import urlparse

from django.conf import settings
from django.templatetags.static import static

_IMAGE_EXTENSIONS = (".avif", ".webp", ".jpg", ".jpeg", ".png")


def resolve_model_image_url(image_field, image_url, local_subdir, fallback_relpath):
    """Resolve an image URL preferring existing uploads, local static copies, then external URL."""
    if image_field and image_field.name:
        try:
            if image_field.storage.exists(image_field.name):
                return image_field.url
        except OSError:
            pass

    if image_url:
        parsed_name = Path(urlparse(image_url).path).name
        if parsed_name:
            local_dir = Path(settings.BASE_DIR) / "static" / "images" / local_subdir
            stem = Path(parsed_name).stem
            candidates = [parsed_name] + [f"{stem}{ext}" for ext in _IMAGE_EXTENSIONS]
            for candidate in candidates:
                if (local_dir / candidate).is_file():
                    return static(f"images/{local_subdir}/{candidate}")
        return image_url

    return static(fallback_relpath)
