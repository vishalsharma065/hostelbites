from django.shortcuts import render, redirect, get_object_or_404
from django.core.cache import cache
from django.core.mail import send_mail
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

import random

from .models import Order, DeliveryAgent


# ------------------------- Order Views ---------------------------- #

@login_required
def available_orders(request):
    orders = Order.objects.filter(is_assigned=False, assigned_to__isnull=True)
    return render(request, 'accounts/available_orders.html', {'orders': orders})


@login_required
def accept_order(request, order_id):
    agent = DeliveryAgent.objects.get(user=request.user)
    order = Order.objects.get(id=order_id)

    if order.assigned_to is None:
        order.assigned_to = agent  # ✅ Assign the DeliveryAgent, not the user
        order.is_assigned = True
        order.save()

    return redirect('my_deliveries')


@login_required
def my_deliveries(request):
    delivery_agent = get_object_or_404(DeliveryAgent, user=request.user)
    orders = Order.objects.filter(assigned_to=delivery_agent)
    return render(request, 'accounts/my_deliveries.html', {'orders': orders})


# -------------------------- OTP Views ---------------------------- #

def send_otp_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        if email and email.endswith('@vitbhopal.ac.in'):
            otp = str(random.randint(100000, 999999))
            cache.set(email, otp, timeout=300)  # store OTP for 5 minutes

            try:
                # Try sending OTP to email
                send_mail(
                    subject='Your VIT Bhopal Login OTP',
                    message=f'Your OTP is: {otp}',
                    from_email='hostelbitesvitb@gmail.com',
                    recipient_list=[email],
                    fail_silently=False,
                )
                messages.success(request, "OTP sent successfully!")
                request.session['email'] = email
                return redirect('verify_otp')

            except Exception as e:
                print("❌ Email sending failed:", e)
                messages.error(request, f"Failed to send OTP: {str(e)}")

        else:
            messages.error(request, "Only @vitbhopal.ac.in emails are allowed!")

    return render(request, 'accounts/send_otp.html')


def verify_otp_view(request):
    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        email = request.session.get('email')

        if email and entered_otp == cache.get(email):
            cache.delete(email)

            # Check if user already exists
            user, created = User.objects.get_or_create(username=email.split('@')[0], email=email)

            if created:
                # Optionally set a password or mark it unusable
                user.set_unusable_password()
                user.save()
                # DeliveryAgent will auto-create via signal
                messages.success(request, "Account created and verified!")

            # Log the user in (optional)
            from django.contrib.auth import login
            login(request, user)

            return redirect('home')  # or wherever you want

        messages.error(request, "Invalid OTP. Try again!")

    return render(request, 'accounts/verify_otp.html')



# ------------------------- Static Pages -------------------------- #

def home_view(request):
    return render(request, 'accounts/home.html')


def menu(request):
    return render(request, 'accounts/menu.html')


def contact(request):
    return render(request, 'accounts/contact.html')


def cart(request):
    return render(request, 'accounts/cart_index.html')
def checkout(request):
    return render(request, 'accounts/checkout.html')
