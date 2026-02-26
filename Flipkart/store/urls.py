from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:id>/', views.product_detail, name='detail'),
    path('add/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('mobiles/', views.mobiles, name='mobiles'),
    path('cart/', views.cart_view, name='cart'),
    path('remove/<int:id>/', views.remove_from_cart, name='remove'),
]