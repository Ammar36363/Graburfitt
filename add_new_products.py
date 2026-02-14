import os
import django
import shutil

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CodeAlpha_Ecommerce.settings')
django.setup()

from django.conf import settings
from shop.models import Product

def import_products():
    media_root = settings.MEDIA_ROOT
    if not os.path.exists(media_root):
        print(f"Media directory not found: {media_root}")
        return

    # List of all image files in media root
    valid_extensions = ('.jpg', '.jpeg', '.png', '.webp')
    image_files = [f for f in os.listdir(media_root) if f.lower().endswith(valid_extensions) and os.path.isfile(os.path.join(media_root, f))]

    print(f"Found {len(image_files)} images in media folder.")

    for image_file in image_files:
        # Check if product with this image already exists
        # We need to check exact path relative to MEDIA_ROOT, or just filename if uploaded directly
        # Django stores relative path in FileField
        
        # Try to find if any product has this image
        # Note: product.image.name usually includes the upload_to path if applicable, but here they are likely in root of media
        
        existing = False
        for product in Product.objects.all():
            if product.image and os.path.basename(product.image.name) == image_file:
                existing = True
                print(f"Skipping {image_file} (Product {product.name} already exists)")
                break
        
        if not existing:
            # Create new product
            name = os.path.splitext(image_file)[0].replace('-', ' ').replace('_', ' ').title()
            # Clean up WhatsApp names
            if "Whatsapp" in name:
                name = f"Streetwear Drop {image_files.index(image_file) + 1}"
            
            # Specific names for new drops
            if "New" in name and "New1" not in name:
                 name = "Cyber Hoodie V1"
            elif "New1" in name:
                 name = "Cyber Hoodie V2"

            product = Product.objects.create(
                name=name,
                price=1800.00,
                description="Fresh drop. Limited edition streetwear.",
                image=image_file # Since it's in media root, just filename should work if we assume it's already there
            )
            print(f"Created Product: {product.name} ({image_file})")

if __name__ == '__main__':
    import_products()
