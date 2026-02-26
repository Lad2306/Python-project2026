from django.shortcuts import render, redirect
from .models import Product, Cart
from django.contrib.auth.decorators import login_required
from .models import Product, Category
from .models import Cart

# Create your views here.

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'detail.html', {'product': product})


@login_required
def add_to_cart(request, id):
    product = Product.objects.get(id=id)
    Cart.objects.create(user=request.user, product=product)
    return redirect('home')

def mobiles(request):
    category = Category.objects.get(name="Mobiles")
    products = Product.objects.filter(category=category)
    return render(request, 'mobiles.html', {'products': products})

@login_required
def cart_view(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = 0
    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


@login_required
def remove_from_cart(request, id):
    item = Cart.objects.get(id=id)
    item.delete()
    return redirect('cart')