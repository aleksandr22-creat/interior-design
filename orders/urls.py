from django.contrib.auth.views import LoginView
from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Вход делает готовый Django, выход — своя функция (см. views.logout_view)
    path('login/', LoginView.as_view(template_name='orders/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),

    # Заявки пользователя
    path('orders/', views.my_orders, name='my_orders'),
    path('orders/create/', views.order_create, name='order_create'),
    path('orders/<int:pk>/delete/', views.order_delete, name='order_delete'),

    # Функционал администратора
    path('panel/orders/', views.admin_orders, name='admin_orders'),
    path('panel/orders/<int:pk>/status/', views.admin_order_status, name='admin_order_status'),
    path('panel/categories/', views.category_list, name='category_list'),
    path('panel/categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('panel/categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
]
