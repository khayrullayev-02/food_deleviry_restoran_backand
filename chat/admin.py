from django.contrib import admin
from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'sender', 'receiver', 'message_preview', 'created_at', 'read_at')
    list_filter = ('created_at', 'read_at')
    search_fields = ('order__id', 'sender__email', 'receiver__email', 'message')
    raw_id_fields = ('order', 'sender', 'receiver')

    def message_preview(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    message_preview.short_description = 'Message'