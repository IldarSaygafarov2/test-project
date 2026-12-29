from django.template import Library
from blog_app.models import Category

register = Library()

@register.simple_tag()  # делаем функция доступной внутри html файлов
def get_categories():
    return Category.objects.all()