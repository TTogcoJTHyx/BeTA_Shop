from django.shortcuts import get_object_or_404, render
from django.shortcuts import redirect
from django.http import HttpResponseBadRequest
from django.views.decorators.http import require_POST
from django.utils.http import url_has_allowed_host_and_scheme

from .models import Product


def product_list(request):
    products = Product.objects.order_by('id')
    category = request.GET.get('category', '')
    if category:
        products = products.filter(category=category)
    return render(request, 'catalog/product_list.html', {
        'products': products,
        'selected_category': category,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'catalog/product_detail.html', {'product': product})


def cart(request):
    quantities = request.session.get('cart', {})
    products = Product.objects.filter(slug__in=quantities).order_by('id')
    items = [
        {'product': product, 'quantity': quantities[product.slug]}
        for product in products
    ]
    return render(request, 'catalog/cart.html', {'items': items})


@require_POST
def cart_change(request, slug):
    product = get_object_or_404(Product, slug=slug)
    quantities = request.session.get('cart', {})
    action = request.POST.get('action')
    if action == 'add':
        quantities[product.slug] = quantities.get(product.slug, 0) + 1
    elif action == 'remove':
        quantities.pop(product.slug, None)
    elif action == 'update':
        try:
            quantity = int(request.POST.get('quantity', ''))
        except ValueError:
            return HttpResponseBadRequest('Кількість має бути цілим числом.')
        if quantity < 1:
            return HttpResponseBadRequest('Кількість має бути більшою за нуль.')
        quantities[product.slug] = quantity
    else:
        return HttpResponseBadRequest('Невідома дія.')
    request.session['cart'] = quantities
    if action == 'add':
        next_url = request.POST.get('next', '')
        if url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
            return redirect(next_url)
        return redirect('catalog:product_list')
    return redirect('catalog:cart')
