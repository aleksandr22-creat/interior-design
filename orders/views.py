from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import OrderForm, RegisterForm
from .models import Category, Order


def home(request):
    return render(request, 'orders/home.html')


def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('login')
    return render(request, 'orders/register.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/my_orders.html', {'orders': orders})


@login_required
def order_create(request):
    form = OrderForm(request.POST or None)
    if form.is_valid():
        order = form.save(commit=False)
        order.user = request.user
        order.save()
        return redirect('my_orders')
    return render(request, 'orders/order_form.html', {'form': form})


@login_required
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    order.delete()
    return redirect('my_orders')


@login_required
def admin_orders(request):
    if not request.user.is_staff:
        return redirect('home')
    return render(request, 'orders/admin_orders.html', {'orders': Order.objects.all()})


@login_required
def admin_order_status(request, pk):
    if not request.user.is_staff:
        return redirect('home')

    order = get_object_or_404(Order, pk=pk)
    status = request.GET.get('status')
    if status in ['new', 'in_work', 'done']:
        order.status = status
        order.save()
    return redirect('admin_orders')


@login_required
def category_list(request):
    if not request.user.is_staff:
        return redirect('home')

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        if name and not Category.objects.filter(name=name).exists():
            Category.objects.create(name=name)
        return redirect('category_list')

    return render(request, 'orders/category_list.html', {
        'categories': Category.objects.all(),
    })


@login_required
def category_edit(request, pk):
    if not request.user.is_staff:
        return redirect('home')

    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        if name and not Category.objects.filter(name=name).exclude(pk=category.pk).exists():
            category.name = name
            category.save()
        return redirect('category_list')

    return render(request, 'orders/category_edit.html', {'category': category})


@login_required
def category_delete(request, pk):
    if not request.user.is_staff:
        return redirect('home')

    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('category_list')
