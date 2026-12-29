# все ссылки приложения blog_app
from django.urls import path
from . import views

# http://127.0.0.1:8000/ home_page()
# http://127.0.0.1:8000/about/ about_page()
# http://127.0.0.1:8000/contacts/ contacts_page()

urlpatterns = [
    path('', views.home_page, name='home'),
    path('about/', views.about_page, name='about'),
    path('contacts/', views.contacts_page, name='contacts'),
    path('faqs/', views.faqs_page, name='faqs'),
    path('articles/', views.articles_page, name='articles'),
    path('articles/search/', views.search, name='search'),
    path('articles/category/<int:category_id>/', views.articles_by_category, name='category-articles'),
    path('articles/<int:article_id>/', views.article_detail, name='article-detail'),
    path('articles/<int:article_id>/update/', views.update_article, name='article-update'),
    path('articles/<int:article_id>/delete/', views.delete_article, name='article-delete'),
    path('articles/create/', views.create_article, name='article-create'),
    path('articles/<int:article_id>/vote/<str:action>/', views.add_vote, name='vote')
]

# articles/<int:article_id>/update/ views.update_article
# articles/<int:article_id>/delete/ views.delete_article
