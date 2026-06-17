from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.db.models import Q
from .models import Tovar, Order, OrderArticul, PickupPoints, UserCas
from .forms import TovarForm, OrderForm

# ===== ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ =====
def is_admin(user):
    """Проверка, что пользователь администратор"""
    return user.is_authenticated and user.role == 'admin'

def is_manager_or_admin(user):
    """Проверка, что пользователь менеджер или администратор"""
    return user.is_authenticated and user.role in ['manager', 'admin']

# ===== ВХОД / ВЫХОД =====
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('product_list')
        else:
            messages.error(request, 'Неверный логин или пароль')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

# ===== ТОВАРЫ =====
def product_list(request):
    products = Tovar.objects.all()

    # Поиск (по текстовым полям)
    q = request.GET.get('q', '')
    if q:
        products = products.filter(
            Q(name__icontains=q) |
            Q(description__icontains=q) |
            Q(provider__icontains=q) |
            Q(manufacturer__icontains=q) |
            Q(category__icontains=q) |
            Q(articul__icontains=q)
        )

    # Фильтр по диапазону скидки (для варианта В1: 0-12.99, 13-16.99, 17+)
    discount_filter = request.GET.get('discount_filter', '')
    if discount_filter == '0-12.99':
        products = products.filter(discount__gte=0, discount__lte=12.99)
    elif discount_filter == '13-16.99':
        products = products.filter(discount__gte=13, discount__lte=16.99)
    elif discount_filter == '17+':
        products = products.filter(discount__gte=17)

    # Сортировка
    sort = request.GET.get('sort', '')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'quantity_asc':
        products = products.order_by('quantity')
    elif sort == 'quantity_desc':
        products = products.order_by('-quantity')

    context = {
        'products': products,
        'q': q,
        'discount_filter': discount_filter,
        'sort': sort,
    }
    return render(request, 'product_list.html', context)

@user_passes_test(is_admin)
def product_create(request):
    if request.method == 'POST':
        form = TovarForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Товар "{product.name}" добавлен!')
            return redirect('product_list')
    else:
        form = TovarForm()
    return render(request, 'product_form.html', {'form': form})

@user_passes_test(is_admin)
def product_edit(request, pk):
    product = get_object_or_404(Tovar, pk=pk)
    if request.method == 'POST':
        form = TovarForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Товар "{product.name}" обновлён!')
            return redirect('product_list')
    else:
        form = TovarForm(instance=product)
    return render(request, 'product_form.html', {'form': form, 'product': product})

@user_passes_test(is_admin)
def product_delete(request, pk):
    product = get_object_or_404(Tovar, pk=pk)
    # Проверяем, есть ли товар в заказах
    if OrderArticul.objects.filter(products=product).exists():
        messages.error(request, 'Нельзя удалить товар, который присутствует в заказах.')
        return redirect('product_list')
    product.delete()
    messages.success(request, f'Товар "{product.name}" удалён.')
    return redirect('product_list')

# ===== ЗАКАЗЫ =====
@user_passes_test(is_manager_or_admin)
def order_list(request):
    orders = Order.objects.select_related('pickup_adress', 'client_fio')
    return render(request, 'order_list.html', {'orders': orders})

@user_passes_test(is_admin)
def order_create(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            messages.success(request, f'Заказ #{order.id} создан!')
            return redirect('order_list')
    else:
        form = OrderForm()
    return render(request, 'order_form.html', {'form': form})

@user_passes_test(is_admin)
def order_edit(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, f'Заказ #{order.id} обновлён!')
            return redirect('order_list')
    else:
        form = OrderForm(instance=order)
    return render(request, 'order_form.html', {'form': form, 'order': order})

@user_passes_test(is_admin)
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    order.delete()
    messages.success(request, f'Заказ #{order.id} удалён.')
    return redirect('order_list')