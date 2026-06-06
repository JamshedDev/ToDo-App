from django.contrib import admin
from .models import Task

# Register your models here.
class TaskModelAdmin(admin.ModelAdmin):
    list_display=['task','is_completed','created_at']
    search_fields=['task']

admin.site.register(Task,TaskModelAdmin)
