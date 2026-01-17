from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'owner', 'is_done', 'created_at')
    list_filter = ('owner', 'is_done')
    search_fields = ('title', 'description', 'owner_username')
