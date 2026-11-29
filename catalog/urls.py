from django.urls import path

from . import views

app_name = 'catalog'

urlpatterns = [
    path('cart/', views.cart, name='cart'),
    path('cart/<slug:slug>/', views.cart_change, name='cart_change'),
    path('', views.product_list, name='product_list'),
    path('products/<slug:slug>/', views.product_detail, name='product_detail'),
]
