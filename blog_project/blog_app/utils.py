from .models import Like, Dislike

def create_like_dislike(article):
    try:
        article.likes  # пытаемся получить лайки новости
    except Exception as e:
        Like.objects.create(article=article)

    try:
        article.dislikes  # пытаемся получить лайки новости
    except Exception as e:
        Dislike.objects.create(article=article)