from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


# -------------------------
# انواع شرط‌ها
# -------------------------
class AlertConditionType(models.TextChoices):
    PRICE_ABOVE = 'price_above', _('قیمت بالاتر از مقدار')
    PRICE_BELOW = 'price_below', _('قیمت پایین‌تر از مقدار')
    VOLUME_SPIKE = 'volume_spike', _('افزایش غیرعادی حجم')
    MA_CROSS = 'ma_cross', _('تقاطع میانگین متحرک')
    CUSTOM = 'custom', _('شرط سفارشی')


# -------------------------
# وضعیت هشدار
# -------------------------
class AlertStatus(models.TextChoices):
    PENDING = 'pending', _('در انتظار ارسال')
    SENT = 'sent', _('ارسال شده')
    FAILED = 'failed', _('ناموفق')
    SKIPPED = 'skipped', _('رد شده')


# -------------------------
# اسنپ‌شات قیمت ارز
# -------------------------
class CoinSnapshot(models.Model):
    coin_id = models.CharField(_("شناسه کوین"), max_length=100)
    symbol = models.CharField(_("نماد ارز"), max_length=20)
    name = models.CharField(_("نام ارز"), max_length=100)

    rank = models.PositiveIntegerField(_("رتبه بازار"), null=True, blank=True)

    price_usd = models.DecimalField(_("قیمت (دلار)"), max_digits=20, decimal_places=8)
    volume_24h = models.DecimalField(_("حجم ۲۴ ساعته"), max_digits=30, decimal_places=2, null=True, blank=True)
    market_cap = models.DecimalField(_("ارزش بازار"), max_digits=30, decimal_places=2, null=True, blank=True)

    percent_change_24h = models.DecimalField(_("درصد تغییر ۲۴ ساعته"), max_digits=10, decimal_places=4, null=True, blank=True)

    snapshot_time = models.DateTimeField(_("زمان ثبت اطلاعات"), db_index=True)

    created_at = models.DateTimeField(_("زمان ایجاد رکورد"), auto_now_add=True)

    class Meta:
        verbose_name = "اسنپ‌شات ارز"
        verbose_name_plural = "اسنپ‌شات‌های ارز"
        ordering = ['-snapshot_time', 'rank']

        indexes = [
        models.Index(fields=["symbol", "-snapshot_time"]),
        models.Index(fields=["coin_id", "-snapshot_time"]),
        models.Index(fields=["rank"]),
    ]

    def __str__(self):
        return f"{self.symbol} - {self.price_usd}"


# -------------------------
# شرط هشدار کاربر
# -------------------------
class AlertCondition(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name=_("کاربر"),
        on_delete=models.CASCADE,
        related_name='alert_conditions'
    )
    name = models.CharField("نام شرط", max_length=200)


    coin_symbol = models.CharField(_("نماد ارز"), max_length=20)

    condition_type = models.CharField(
        _("نوع شرط"),
        max_length=30,
        choices=AlertConditionType.choices
    )

    params_json = models.JSONField(_("پارامترهای شرط (JSON)"), default=dict)

    is_active = models.BooleanField(_("فعال است؟"), default=True)

    created_at = models.DateTimeField(_("زمان ایجاد"), auto_now_add=True)
    updated_at = models.DateTimeField(_("آخرین ویرایش"), auto_now=True)

    last_triggered_at = models.DateTimeField(_("آخرین زمان فعال شدن"), null=True, blank=True)

    class Meta:
        verbose_name = "شرط هشدار"
        verbose_name_plural = "شرط‌های هشدار"
        ordering = ['-created_at']

        indexes = [
        models.Index(fields=["coin_symbol", "is_active"]),
        models.Index(fields=["user", "is_active"]),
    ]

    def __str__(self):
        return f"{self.user.username} - {self.coin_symbol}"


# -------------------------
# لاگ هشدار
# -------------------------
class AlertLog(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name=_("کاربر"),
        on_delete=models.CASCADE,
        related_name='alert_logs'
    )

    condition = models.ForeignKey(
        AlertCondition,
        verbose_name=_("شرط مربوطه"),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='logs'
    )

    coin_symbol = models.CharField(_("نماد ارز"), max_length=20)

    message = models.TextField(_("متن پیام هشدار"))

    status = models.CharField(
        _("وضعیت ارسال"),
        max_length=20,
        choices=AlertStatus.choices,
        default=AlertStatus.PENDING
    )

    triggered_at = models.DateTimeField(_("زمان فعال شدن"))
    sent_at = models.DateTimeField(_("زمان ارسال"), null=True, blank=True)

    error_message = models.TextField(_("خطای احتمالی"), null=True, blank=True)

    created_at = models.DateTimeField(_("زمان ثبت"), auto_now_add=True)

    class Meta:
        verbose_name = "لاگ هشدار"
        verbose_name_plural = "لاگ‌های هشدار"
        ordering = ['-triggered_at']

        
        indexes = [
        models.Index(fields=["user", "-triggered_at"]),
        models.Index(fields=["coin_symbol", "-triggered_at"]),
        models.Index(fields=["status"]),
    ]

    def __str__(self):
        return f"{self.coin_symbol} - {self.status}"
