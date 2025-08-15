from django.contrib import admin
from .models import Post, Like

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id','author','created_at','content')
    search_fields = ('author__username','content')

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('id','user','post','created_at')
    search_fields = ('user__username',)
