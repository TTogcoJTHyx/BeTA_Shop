from .models import Product


def cart_count(request):
    quantities = request.session.get('cart', {})
    slugs = Product.objects.filter(slug__in=quantities).values_list('slug', flat=True)
    return {'cart_count': sum(quantities[slug] for slug in slugs)}
