from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('activities/', views.activities_view, name='activity-list-create'),
    path('logout/', views.logout_view, name='logout'),
]