from django.contrib import admin

from .models import Person, Todo

admin.site.register(Person)

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'importance', 'completed', 'owner')
    search_fields = ('title', 'description', 'owner__name')
    list_filter = ('importance', 'completed')