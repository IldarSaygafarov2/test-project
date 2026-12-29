from django.shortcuts import render, redirect
from .models import (
    FAQ,
    Category,
    Article,
    ArticleImage,
    ArticleComment,
    Like,
Dislike,
ArticleViewsCount
)
from .forms import ArticleCommentForm, ArticleForm
from . import utils
from django.core.paginator import Paginator
# Create your views here.
# templates
# categories -> templates -> categories
# products -> templates -> products

# http
def home_page(request):
    all_articles = Article.objects.all()

    most_viewed_articles = all_articles.order_by('-views_quantity')[:5]
    recently_added_articles = all_articles.order_by('-created_at')[:5]
    context = {
        'most_viewed_articles': most_viewed_articles,
        'recently_added_articles': recently_added_articles
    }
    return render(request, 'blog_app/index.html', context)


def about_page(request):
    return render(request, 'blog_app/about.html')


def contacts_page(request):
    return render(request, 'blog_app/contacts.html')


def faqs_page(request):
    faqs = FAQ.objects.all()  # select * from faqs
    context = {'faqs': faqs}
    return render(request, 'blog_app/faqs.html', context)


def articles_page(request):
    articles = Article.objects.all()
    # [Article(1), Article(1),Article(1),Article(1),Article(1),Article(1),Article(1),Article(1),]
    paginator = Paginator(articles, 3)  #
    # [(1, (Article(1), Article(1), Article(1))), (2, (Article(1), Article(1), Article(1))), (Article(1), Article(1)), ]
    page = request.GET.get('page')  # http://127.0.0.1:8000/articles/?page=2
    articles = paginator.get_page(page)  # получаем новости указанной страницы

    context = {
        'articles': articles
    }
    return render(request, 'blog_app/articles.html', context)

# templatetags
def articles_by_category(request, category_id):
    # получение уникального значения
    category = Category.objects.get(id=category_id)  # спорт->1
    articles = Article.objects.filter(category=category)

    context = {
        'category_id': category_id,
        'articles': articles
    }
    return render(request, 'blog_app/articles.html', context)

# /articles/category/2/

# сделать отображение страницы about
# 1) создать about.html
# 2) написать функцию для отрисовки about.html
# 3) добавить новую ссылку в blog_app/urls.py
# http://127.0.0.1:8000/about/

from django.db.models import Count

def article_detail(request, article_id):
    article = Article.objects.annotate(
        total_comments=Count('articlecomment'),
        total_likes=Count('likes__user'),
        total_dislikes=Count('dislikes__user'),
    ).get(id=article_id)

    utils.create_like_dislike(article)

    related_articles = Article.objects.filter(
        category=article.category
    ).exclude(id=article.id)



    # получить все фотографии сделав фильтрация по article
    photos = ArticleImage.objects.filter(article=article)
    comments = ArticleComment.objects.filter(article=article)

    if request.method == 'POST':
        form = ArticleCommentForm(data=request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.author = request.user
            comment.save()
            return redirect('article-detail', article_id)
    else:
        form = ArticleCommentForm()

    if request.user.is_authenticated:
        # .get_or_create(key=value) -> obj, true/false
        obj, created = ArticleViewsCount.objects.get_or_create(article=article, user=request.user)
        if created:
            article.views_quantity += 1
            article.save()

    context = {
        'article_detail': article,
        'photos': photos,
        'form': form,
        'comments': comments,
        'related_articles': related_articles
    }
    return render(request, 'blog_app/article_detail.html', context)


def create_article(request):
    if request.method == 'POST':
        form = ArticleForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()

            photos = request.FILES.getlist('photos')
            for photo in photos:
                ArticleImage.objects.create(article=article, image=photo)
            return redirect('article-detail', article.id)
    else:
        form = ArticleForm()
    context = {
        'page_title': 'Создать новость',
        'btn_text': 'Создать',
        'form': form,
    }
    return render(request, 'blog_app/article_form.html', context)

import os

def update_article(request, article_id):
    article = Article.objects.get(id=article_id)
    if request.method == 'POST':
        form = ArticleForm(instance=article, data=request.POST, files=request.FILES)
        old_photo = article.photo  # путь до файла фотки

        if form.is_valid():
            if old_photo and request.FILES.get('photo'):
                os.remove(f'media/{old_photo}')  # articles/previews/photo.jpg

            form.save()  # сохранение новых данных
            # TODO: сделать точечное изменение фотографий из галереи
            return redirect('article-detail', article_id)

    else:
        form = ArticleForm(instance=article)

    context = {
        'page_title': 'Изменить новость',
        'btn_text': 'Изменить',
        'form': form,
    }
    return render(request, 'blog_app/article_form.html', context)


def delete_article(request, article_id):
    article = Article.objects.get(id=article_id)
    if request.method == 'POST':
        article.delete()
        return redirect('articles')

    context = {
        'article': article
    }
    return render(request, 'blog_app/article_delete.html', context)


def add_vote(request, article_id, action):
    article = Article.objects.get(id=article_id)

    utils.create_like_dislike(article)
    # related_name=likes
    # Like
    user = request.user

    if action == 'add_like':
        if user in article.likes.user.all():
            article.likes.user.remove(user.id)
        else:
            article.likes.user.add(user.id)
            article.dislikes.user.remove(user.id)
    elif action == 'add_dislike':
        if user in article.dislikes.user.all():
            article.dislikes.user.remove(user.id)
        else:
            article.dislikes.user.add(user.id)
            article.likes.user.remove(user.id)


    return redirect('article-detail', article.pk)

# статья
def search(request):
    q = request.GET.get('q', '')  # None
    articles = Article.objects.filter(name__iregex=q)
    context = {
        'articles': articles
    }
    return render(request, 'blog_app/search_results.html', context)
