from django.http import HttpResponse, Http404
from django.views import View

# Function-Based Views (для статических маршрутов)
def home_page(request):
    return HttpResponse("<h1>Добро пожаловать на главную страницу!</h1>")

def about_page(request):
    return HttpResponse("<h1>О нас</h1><p>Это страница о нашей лабораторной работе в FEFU.</p>")

# Class-Based View (для динамического маршрута)
class StudentProfileView(View):
    def get(self, request, student_id):
        # Простая проверка для демонстрации 404
        if student_id > 100:
            raise Http404(f"Студент с ID {student_id} не найден.")
        return HttpResponse(f"<h1>Профиль студента</h1><p>ID студента: {student_id}</p>")

# Еще один пример Function-Based View для динамического маршрута
def course_detail(request, course_slug):
    # В реальном приложении здесь был бы поиск в базе данных по course_slug
    return HttpResponse(f"<h1>Информация о курсе</h1><p>Slug курса: {course_slug}</p>")