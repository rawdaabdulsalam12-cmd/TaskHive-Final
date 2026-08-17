from django.contrib import admin
from .models import Task, Bid


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'budget', 'created_by', 'status', 'created_at']
    list_filter = ['status', 'category']
    search_fields = ['title', 'description']


@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
    list_display = ['task', 'freelancer', 'amount', 'created_at']
