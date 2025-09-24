from django.contrib import admin
from .models import HeatmapEvent


@admin.register(HeatmapEvent)
class HeatmapEventAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'lat', 'lng', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('order__id',)
    raw_id_fields = ('order',)
    actions = ['generate_heatmap_summary']

    def generate_heatmap_summary(self, request, queryset):
        count = queryset.count()
        self.message_user(request, f"Selected {count} heatmap events")
    generate_heatmap_summary.short_description = "Summarize selected heatmap events"