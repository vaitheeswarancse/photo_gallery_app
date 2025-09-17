from django.contrib import admin
from .models import Photo

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'created_at', 'deleted')
    list_filter = ('deleted', 'created_at')
    search_fields = ('title', 'description', 'tags', 'user__username')
