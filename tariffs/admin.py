from django.contrib import admin
from django.contrib.auth.models import User
from .models import Tariff, Feature


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Tariff)
class TariffAdmin(admin.ModelAdmin):
    list_display = ('name', 'price_monthly', 'is_promo', 'internet_gb', 'minutes', 'sms')
    list_filter = ('is_promo', 'features')
    search_fields = ('name', 'description')
    filter_horizontal = ('features',)


# Регистрация User в админке (если нужно видеть пользователей)
admin.site.unregister(User)

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_staff', 'date_joined')
    search_fields = ('username',)
    ordering = ('-date_joined',)