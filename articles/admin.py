from django.contrib import admin
from .models import Articles, Comment

class CommentInLine(admin.TabularInline):
    model = Comment
    extra = 0

class ArticleAdmin(admin.ModelAdmin):
    inlines = [CommentInLine]


admin.site.register(Articles, ArticleAdmin )
admin.site.register(Comment)
