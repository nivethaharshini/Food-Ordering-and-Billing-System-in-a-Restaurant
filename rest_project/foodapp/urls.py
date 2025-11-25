from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/',views.menu, name='menu'),
    path('order/', views.order, name='order'),
    path('bill/<int:order_id>/', views.bill_view, name='bill'),
    path('login/', auth_views.LoginView.as_view(template_name='foodapp/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('kitchen/', views.kitchen_view, name='kitchen'),
    path('cancel_order/<str:customer_name>/', views.cancel_order_view, name='cancel_order'),
    path('complete_order/<int:order_id>/', views.complete_order, name='complete_order'),
    path('completed_orders/', views.completed_orders_view, name='completed_orders'),

]