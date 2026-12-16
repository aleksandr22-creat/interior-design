from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import OrderForm, RegisterForm
from .models import Category, Order


def is_admin(user):
    """Администратор — это пользователь с галочкой «Статус сотрудника»."""
    return user.is_staff or user.is_superuser


# ------------------------- Главная страница -------------------------
def home(request):
    return render(request, 'orders/home.html')


# --------------------------- Регистрация ----------------------------
def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('login')          # после регистрации — на страницу входа
    return render(request, 'orders/register.html', {'form': form})


# ------------------------------ Выход -------------------------------
@login_required
def logout_view(request):
    logout(request)                       # чистим сессию пользователя
    return redirect('home')


# ------------------------ Заявки пользователя -----------------------
@login_required
def my_orders(request):
    """Просмотр своих заявок."""
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/my_orders.html', {'orders': orders})


@login_required
def order_create(request):
    """Создание заявки на разработку дизайна интерьера."""
    form = OrderForm(request.POST or None)
    if form.is_valid():
        order = form.save(commit=False)   # пока не сохраняем
        order.user = request.user         # подставляем текущего пользователя
        order.save()
        return redirect('my_orders')
    return render(request, 'orders/order_form.html', {'form': form})


@login_required
def order_delete(request, pk):
    """Удаление своей заявки."""
    order = get_object_or_404(Order, pk=pk, user=request.user)  # только свою!
    order.delete()
    return redirect('my_orders')


# ------------------- Функционал администратора ----------------------
@login_required
def admin_orders(request):
    """Список всех заявок."""
    if not is_admin(request.user):
        return redirect('home')
    return render(request, 'orders/admin_orders.html', {'orders': Order.objects.all()})


@login_required
def admin_order_status(request, pk):
    """Смена статуса заявки на «Принято в работу» или «Выполнено»."""
    if not is_admin(request.user):
        return redirect('home')

    order = get_object_or_404(Order, pk=pk)
    status = request.GET.get('status')
    if status in ['new', 'in_work', 'done']:
        order.status = status
        order.save()
    return redirect('admin_orders')


@login_required
def category_list(request):
    """Управление категориями: показать список и добавить новую."""
    if not is_admin(request.user):
        return redirect('home')

    if request.method == 'POST':                 # нажали «Добавить»
        name = request.POST.get('name', '').strip()
        # добавляем, только если такой категории ещё нет (иначе ошибка базы)
        if name and not Category.objects.filter(name=name).exists():
            Category.objects.create(name=name)
        return redirect('category_list')

    return render(request, 'orders/category_list.html', {
        'categories': Category.objects.all(),
    })


@login_required
def category_edit(request, pk):
    """Переименование категории."""
    if not is_admin(request.user):
        return redirect('home')

    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        # новое название не должно совпадать с другой категорией
        if name and not Category.objects.filter(name=name).exclude(pk=category.pk).exists():
            category.name = name
            category.save()
        return redirect('category_list')

    return render(request, 'orders/category_edit.html', {'category': category})


@login_required
def category_delete(request, pk):
    """Удаление категории."""
    if not is_admin(request.user):
        return redirect('home')

    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('category_list')
