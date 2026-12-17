from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db import transaction
from .models import *


def register(request):
    form = UserCreationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.save())
        return redirect('/')
    return render(request, 'auth.html', {'form':form, 'signup':True})

def basket(request):
    cart = request.session.get('cart', {})
    items = list(Print.objects.filter(pk__in=cart))
    for item in items:
        item.qty = cart[str(item.pk)]
        item.subtotal = item.qty * item.price
    return items, sum(i.subtotal for i in items)


def home(request, pk=None, page='shop'):
    if page == 'orders' and not request.user.is_authenticated:
        return redirect('/login/?next=/orders/')
    items, total = basket(request)
    return render(request, 'home.html', {
        'page':page, 'items':items, 'total':total, 'prints':Print.objects.all(),
        'print':get_object_or_404(Print, pk=pk) if pk else None,
        'orders':Order.objects.filter(buyer=request.user).order_by('-id') if page=='orders' else [],
    })


@require_POST
def change(request, pk):
    get_object_or_404(Print, pk=pk)
    cart = request.session.get('cart', {})
    key = str(pk)
    qty = min(20, cart.get(key, 0) + (-1 if 'minus' in request.POST else 1))
    if qty > 0:
        cart[key] = qty
    else:
        cart.pop(key, None)
    request.session['cart'] = cart
    return redirect('/cart/')


@login_required
@require_POST
@transaction.atomic
def checkout(request):
    items, total = basket(request)
    if not items:
        return redirect('/cart/')
    order = Order.objects.create(buyer=request.user, total=total)
    for item in items:
        Line.objects.create(order=order, product=item, quantity=item.qty, price=item.price)
    request.session['cart'] = {}
    messages.success(request, 'Order confirmed • No payment taken')
    return redirect('/orders/')
