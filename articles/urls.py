
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Создаем роутер и регистрируем наш ViewSet
router = DefaultRouter()
router.register(r'articles', views.ArticleViewSet, basename='article')

urlpatterns = [
    # --- HTML страницы (ваш старый интерфейс) ---
    path('', views.article_list, name='article_list'),
    path('create/', views.article_create, name='article_create'),
    path('<int:id>/edit/', views.article_edit, name='article_edit'),
    
    # --- API маршруты ---
    # Этот path добавляет префикс 'api/' ко всем маршрутам роутера
    path('api/', include(router.urls)),
]