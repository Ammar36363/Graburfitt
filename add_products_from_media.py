import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CodeAlpha_Ecommerce.settings')
django.setup()

from shop.models import Product
from django.conf import settings
from decimal import Decimal

def add_products_from_media():
    media_root = settings.MEDIA_ROOT
    if not os.path.exists(media_root):
        print(f"Media root not found: {media_root}")
        return

    # Iterate through files in media directory
    # We are looking for files directly in media root based on the user request context (they said "added a few images in the media folder")
    # However, Product model has upload_to='products/', so usually images are in media/products/
    # If the user added them to media root, we should handle that.
    # Let's check both media root and media/products/ just in case, or move them? 
    # For now, let's scan the media root as requested. 
    
    # Actually, if we assign a file path relative to MEDIA_ROOT to the ImageField, it should work.
    
    print(f"Scanning {media_root}...")
    
    for filename in os.listdir(media_root):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp')):
            # check if it is a file
            if not os.path.isfile(os.path.join(media_root, filename)):
                continue
                
            product_name = os.path.splitext(filename)[0].replace('_', ' ').replace('-', ' ').title()
            
            # Check if product already exists to avoid duplicates (naive check by name or image path)
            # Checking by image path is safer
            
            # ImageField stores path relative to MEDIA_ROOT. 
            # If the file is in MEDIA_ROOT, the path is just the filename.
            
            relative_image_path = filename
            
            if Product.objects.filter(image=relative_image_path).exists():
                print(f"Skipping {filename}: Product with this image already exists.")
                continue

            print(f"Adding product for {filename}...")
            
            product = Product(
                name=product_name,
                price=Decimal('1800.00'),
                description="Imported from media folder",
                image=relative_image_path
            )
            product.save()
            print(f"Successfully added {product_name}")

if __name__ == '__main__':
    add_products_from_media()
