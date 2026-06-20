from django.urls import path
from . import views
urlpatterns = [
    path('', views.home,name='home'),
    path('register/',views.register, name='register'),
    path('login/', views.user_login , name='login'),
    path('dashboard/', views.dashboard , name='dashboard'),
    path('logout/', views.user_logout , name='logout'),
    path('create_account/',views.create_account,name='create_account'),
    path('deposit/',views.deposit,name='deposit'),
    path('withdraw/',views.withdraw,name='withdraw'),
    path('transfer/',views.transfer_money,name='transfer'),
    path('transactions/', views.transactions, name='transactions'),
]