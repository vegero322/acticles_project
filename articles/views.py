from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from .forms import ArticleForm
from rest_framework import viewsets
from .models import Article
from .serializers import ArticleSerializer

def article_list(request):
    """Отображение списка всех статей"""
    articles = Article.objects.all()
    return render(request, 'articles/article_list.html', {'articles': articles})

def article_create(request):
    """Создание новой статьи"""
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm()
    
    return render(request, 'articles/article_form.html', {
        'form': form, 
        'page_title': 'Создать новую статью'
    })

def article_edit(request, id):
    """Редактирование существующей статьи"""
    article = get_object_or_404(Article, id=id)
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm(instance=article)
        
    return render(request, 'articles/article_form.html', {
        'form': form, 
        'page_title': f'Редактирование: {article.title}'
    })

class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all().order_by('-created_at')
    serializer_class = ArticleSerializer
