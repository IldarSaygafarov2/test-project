from django.contrib import admin

from .models import Category, FAQ, Article, ArticleImage, ArticleComment


# StackedInline
# TabularInline
class ArticleImageInline(admin.TabularInline):
    model = ArticleImage

class ArticleAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'views_quantity', 'category', 'author', 'created_at']
    list_display_links = ['id', 'name']
    list_editable = ['category', 'author']
    list_filter = ['category', 'author', 'created_at']
    inlines = [ArticleImageInline]


admin.site.register(Category)
admin.site.register(FAQ)
admin.site.register(ArticleComment)
admin.site.register(Article, ArticleAdmin)
