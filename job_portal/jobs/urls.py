from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('add/', views.add_job, name='add_job'),
    path('apply/<int:id>/', views.apply_job, name='apply_job'),
]
