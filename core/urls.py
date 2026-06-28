from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('student/register/', views.student_register, name='student_register'),
    path('employer/register/', views.employer_register, name='employer_register'),
    path('add-work/', views.add_work, name='add_work'),
    path('my-works/', views.my_works, name='my_works'),
    path('works/', views.works_list, name='works_list'),
]