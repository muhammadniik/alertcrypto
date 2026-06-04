from django.contrib import admin
from .models import CoinSnapshot, AlertCondition, AlertLog


from django.db import models
from django.forms import Textarea
from .models import AlertCondition


@admin.register(CoinSnapshot)
class CoinSnapshotAdmin(admin.ModelAdmin):
    list_display = (
        'symbol',
        'name',
        'rank',
        'price_usd',
        'volume_24h',
        'snapshot_time',
    )
    list_filter = ('symbol',)
    search_fields = ('symbol', 'name')


@admin.register(AlertCondition)
class AlertConditionAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'coin_symbol',
        'condition_type',
        'is_active',
        'created_at',
    )
    list_filter = ('condition_type', 'is_active')

    formfield_overrides = {
        models.JSONField: {
            "widget": Textarea(
                attrs={
                    "rows": 4,
                    "cols": 80,
                    "dir": "ltr",  # 👈 این خط مهم است
                    "style": "direction:ltr; text-align:left;"
                }
            )
        },
    }


@admin.register(AlertLog)
class AlertLogAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'coin_symbol',
        'status',
        'triggered_at',
        'sent_at',
    )
    list_filter = ('status',)


