from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('movie/<int:pk>/review/', views.add_review, name='add_review'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    # FIXED LOGOUT
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),

    path('profile/', views.profile, name='profile'),
    path("about/", views.about, name="about"),
]
