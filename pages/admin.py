from django.contrib import admin
from django.utils.html import format_html

from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "message_preview", "created_at")
    list_display_links = ("name",)
    search_fields = ("name", "email", "message")
    list_filter = ("created_at",)
    readonly_fields = ("name", "email", "message", "created_at")
    ordering = ("-created_at",)
    date_hierarchy = "created_at"
    list_per_page = 20

    fieldsets = (
        ("Expéditeur", {"fields": ("name", "email")}),
        ("Demande", {"fields": ("message",)}),
        ("Réception", {"fields": ("created_at",)}),
    )

    @admin.display(description="Aperçu du message")
    def message_preview(self, obj):
        text = obj.message if len(obj.message) <= 70 else f"{obj.message[:70]}…"
        return format_html('<span title="{}">{}</span>', obj.message, text)

    def has_add_permission(self, request):
        return False


admin.site.site_header = "ME-TECH SARL — Administration"
admin.site.site_title = "ME-TECH Admin"
admin.site.index_title = "Gestion du site"
