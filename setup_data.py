import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CodeAlpha_Ecommerce.settings')
django.setup()

from django.contrib.auth.models import User
from shop.models import Product

def create_test_data():
    # Create User
    if not User.objects.filter(username='testuser').exists():
        User.objects.create_user('testuser', 'test@example.com', 'password123')
        print("Created testuser")
    else:
        print("testuser already exists")

    # Create Product
    if not Product.objects.exists():
        Product.objects.create(
            name='Test Product',
            price=99.99,
            description='A sample product for testing.'
        )
        print("Created Test Product")
    else:
        print("Product already exists")

if __name__ == '__main__':
    create_test_data()
