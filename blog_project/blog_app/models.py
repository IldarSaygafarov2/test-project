from django.db import models
from django.contrib.auth.models import User

# Create your models here.

# любой класс, который должен быть таблицей в БД наследуется от models.Model
# название таблицы наследует название приложения, в котором таблица создана

# blog_app -> Category -> blog_app_category

"""
create table if not exists blog_app_category(
    id autoincrement,
    name varchar(30)
)
"""

# models.CharField() - текстовое поле с обязательным ограничением по символам

class Category(models.Model):
    name = models.CharField(max_length=30, unique=True, verbose_name='Название')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class FAQ(models.Model):
    question = models.CharField(max_length=40, unique=True, verbose_name='Вопрос')
    answer = models.TextField(verbose_name='Ответ')

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = 'Вопрос-ответ'
        verbose_name_plural = 'Вопросы-ответы'


"""
создать модель FAQ
question = models.CharField()
answer = models.TextField()
"""

# blank=True - чтобы не заполнять в админ панели
# null=True - чтобы в таблице БД можно было хранить NULL

#views_quantity = models.PositiveIntegerField()  # 1.000.000
#views_quantity = models.PositiveBigIntegerField()  # 1.000.000.000
class Article(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Название')
    short_description = models.TextField(verbose_name='Краткое описание', max_length=200)
    full_description = models.TextField(verbose_name='Полное описание',
                                        blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    views_quantity = models.PositiveSmallIntegerField(default=0, verbose_name='Кол-во просмотров')  # 10.000
    photo = models.ImageField(verbose_name='Фото', blank=True, null=True,
                              upload_to='articles/previews/')  # .png, .jpg, .jpeg. .webp
    category = models.ForeignKey(Category, on_delete=models.CASCADE,
                                 verbose_name='Категория')  # 1 ко многим
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,
                               verbose_name='Автор')

    def get_photo(self):
        if self.photo:
            return self.photo.url
        return 'https://sts-zapchasti.by/wp-content/uploads/2024/07/skoro-zdes-budet-foto-1.png'

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'

# добавить новую таблицы в БД
# зарегистрировать новую модель в admin.py


# article-1, article-2

# articles/gallery/<article_id>/photo.jpg

def generate_image_path(instance, filename):
    return f'articles/gallery/{instance.article.id}/{filename}'


class ArticleImage(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name='Новость')
    image = models.ImageField(upload_to=generate_image_path, verbose_name='Фото')

    def __str__(self):
        return f'{self.article} ({self.image})'

    class Meta:
        verbose_name = 'Фото новости'
        verbose_name_plural = 'Фотки новостей'


class ArticleComment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE,
                                verbose_name='Новость')
    author = models.ForeignKey(User, on_delete=models.SET_NULL,
                               null=True, verbose_name='Пользователь')
    text = models.TextField(verbose_name='Комментарий')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'{self.article} ({self.author})'

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'


class ArticleViewsCount(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)


# Like.objects.filter(article=article)
# article.likes.all()
class Like(models.Model):
    article = models.OneToOneField(Article, on_delete=models.CASCADE, related_name='likes')
    user = models.ManyToManyField(User, related_name='likes')


class Dislike(models.Model):
    article = models.OneToOneField(Article, on_delete=models.CASCADE, related_name='dislikes')
    user = models.ManyToManyField(User, related_name='dislikes')
# like_user
# like_id
# user_id