from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('recruiter/', views.recruiter_dashboard, name='recruiter_dashboard'),
    path('seeker/', views.seeker_dashboard, name='seeker_dashboard'),
]
