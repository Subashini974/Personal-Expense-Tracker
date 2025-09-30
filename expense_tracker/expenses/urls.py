from django.urls import path
from . import views
from .views import SignUpView
from django.contrib.auth import views as auth_views

urlpatterns = [
     path('', views.expense_list, name='expense_list'),
    path('add/', views.expense_create, name='expense_create'),
    path('edit/<int:id>/', views.expense_edit, name='expense_edit'),
    path('delete/<int:id>/', views.expense_delete, name='expense_delete'),
     path('signup/', views.signup, name='signup'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

]
