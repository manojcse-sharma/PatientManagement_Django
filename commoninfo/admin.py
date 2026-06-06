from django.contrib import admin
from .models import UserInfo

@admin.register(UserInfo)
class UserInfoAdmin(admin.ModelAdmin):
    list_display = ('user', 'uniqueID', 'dateOfBirth', 'created_at')
    search_fields = ('uniqueID', 'user__first_name', 'user__last_name')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)
