from django.urls import path
from . import views

from .views import send_otp_view, verify_otp_view, home_view

urlpatterns = [
    path('login/', send_otp_view, name='send_otp'),
    path('login/verify-otp', verify_otp_view, name='verify_otp'),
    path('home/', home_view, name='home'),
    path('home/menu.html/', views.menu, name='menu'),
    path('home/contact.html/', views.contact, name='menu'),
    path('home/cart_index.html/', views.cart, name='menu'),
    path('home/cart_index.html/checkout.html', views.checkout, name='menu'),
    path('home/cart_index.html/cart_index.html', views.cart, name='menu'),
    path('home/cart_index.html/index.html', home_view, name='menu'),
    path('home/cart_index.html/available_orders.html', views.available_orders, name='menu'),
    path('home/cart_index.html/menu.html', views.menu, name='menu'),
    path('home/cart_index.html/contact.html', views.contact, name='menu'),
    path('home/menu.html/available_orders.html',views.available_orders, name='menu'),
    path('home/available_orders.html',views.available_orders, name='menu'),
    path('home/menu.html/contact.html', views.contact, name='contact'),
    path('home/menu.html/cart_index.html', views.cart, name='cart'),
    path('home/menu.html/cart_index.html/contact.html', views.contact, name='cart'),
    path('home/menu.html/index.html', home_view, name='home2'),
    path('home/menu.html/menu.html', views.menu, name='home2'),
    path('home/menu.html/checkout.html', views.checkout, name='checkout2'),
    path('available-orders/', views.available_orders, name='available_orders'),
    path('accept-order/<int:order_id>/', views.accept_order, name='accept_order'),
    path('my-deliveries/', views.my_deliveries, name='my_deliveries'),
]
