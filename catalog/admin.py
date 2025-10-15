from django.contrib import admin
from .models import Game

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ("title", "vendor", "selling_price", "discount", "release_date", "updated_at")
    list_filter = ("vendor",)
    search_fields = ("title", "link")