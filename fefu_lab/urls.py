from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),  # Главная страница: http://127.0.0.1:8000/
    path('about/', views.about_page, name='about'),  # О нас: http://127.0.0.1:8000/about/
    path('student/<int:student_id>/', views.StudentProfileView.as_view(), name='student_profile'),  # Профиль студента
    path('course/<slug:course_slug>/', views.course_detail, name='course_detail'),  # Информация о курсе
]