from django.contrib import admin
from .models import Page, Section

class SectionInline(admin.StackedInline):
    model = Section
    extra = 1

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'template', 'status', 'created_at', 'updated_at')
    list_filter = ('template', 'status', 'created_at')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'
    ordering = ('status', '-created_at')
    inlines = [SectionInline]
