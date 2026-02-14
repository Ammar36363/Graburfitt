from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Product, Order, OrderItem

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('product_list')
    else:
        form = UserCreationForm()
    return render(request, 'shop/register.html', {'form': form})

def product_list(request):
    products = Product.objects.all()
    # specific filter for "New" drops as requested (images named 'new' or 'new1')
    latest_drops = products.filter(image__icontains='new')
    
    # If filter returns empty (e.g. no products yet), fallback to slicing
    if not latest_drops.exists():
        latest_drops = products.order_by('-id')[:5]
        
    return render(request, 'shop/product_list.html', {
        'products': products,
        'latest_drops': latest_drops
    })

def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    return render(request, 'shop/product_detail.html', {'product': product})

# Placeholders for Cart/Order
@login_required
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)
    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1
    request.session['cart'] = cart
    return redirect('cart')

@login_required
def view_cart(request):
    cart = request.session.get('cart', {})
    products = []
    total_price = 0
    
    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        total = product.price * quantity
        products.append({
            'product': product,
            'quantity': quantity,
            'total': total
        })
        total_price += total
        
    return render(request, 'shop/cart.html', {'products': products, 'total_price': total_price})

@login_required
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)
    if product_id in cart:
        del cart[product_id]
    request.session['cart'] = cart
    return redirect('cart')

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart')
        
    if request.method == 'POST':
        order = Order.objects.create(user=request.user)
        total_price = 0
        
        for product_id, quantity in cart.items():
            product = Product.objects.get(id=product_id)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )
            total_price += product.price * quantity
            
        order.total_price = total_price
        order.save()
        
        # Clear cart
        request.session['cart'] = {}
        
        return render(request, 'shop/checkout.html', {'order': order})
        
    return redirect('cart')
