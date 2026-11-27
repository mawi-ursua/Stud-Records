from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('student/add/', views.add_student, name='add_student'),
    path('student/<int:pk>/', views.student_list, name='student_detail'),

    path('login/', auth_views.LoginView.as_view(
        template_name='students/login.html',
        redirect_authenticated_user=True), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
]