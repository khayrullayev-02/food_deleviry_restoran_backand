from django.contrib import admin
from fcm_django.models import FCMDevice

# Avval unregister qilamiz
admin.site.unregister(FCMDevice)

# Keyin qayta ro‘yxatdan o‘tkazamiz
@admin.register(FCMDevice)
class CustomFCMDeviceAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'registration_id', 'type')
