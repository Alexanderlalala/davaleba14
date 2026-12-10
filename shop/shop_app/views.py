from django.shortcuts import render, get_object_or_404
from .models import Product, Cart


def home(request):
    return render(request, 'shop/home.html')


def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/product_list.html', {'products': products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'shop/product_detail.html', {'product': product})


def cart_page(request):
    cart_items = Cart.objects.all()
    total = sum(item.subtotal() for item in cart_items)
    return render(request, 'shop/cart.html', {
        'cart_items': cart_items,
        'total': total,
    })

