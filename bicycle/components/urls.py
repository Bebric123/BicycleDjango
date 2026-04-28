from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path('', ComponentsListView.as_view(), name='home'),
    path('update/<int:pk>', ComponentsUpdateView.as_view(), name='update_component'),
    path('create/', ComponentsCreateView.as_view(), name='create_component' ),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('supplier/<int:pk>', SupplierListView.as_view(), name='suppliers'),
    path('product/<int:pk>', ProdcutListView.as_view(), name='products'),
    path('user_update/<int:pk>', UserUpdateView.as_view(), name='user_update'),
    path('user/', UserListView.as_view(), name='user'),
]
