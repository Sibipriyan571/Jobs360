
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Existing pages
    path('', views.home, name='home'),
    path('search/', views.search_jobs, name='search_jobs'),

    # Authentication pages
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='jobs/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),
]
