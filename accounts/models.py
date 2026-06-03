from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver


class User(AbstractUser):
    email = models.EmailField('آدرس ایمیل', unique=True)
    phone_number = models.CharField('شماره موبایل', max_length=15, blank=True, null=True)

    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'



class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='کاربر')
    is_alerts_suspended = models.BooleanField('هشدارها معلق است؟', default=False)
    
    class Meta:
        verbose_name = 'پروفایل کاربر'
        verbose_name_plural = 'پروفایل‌های کاربران'

    # شناسه سرویس‌ها
    telegram_chat_id = models.CharField('ایدی چت تلگرام',max_length=100, blank=True, null=True)
    rubika_id = models.CharField('ایدی روبیکا',max_length=100, blank=True, null=True)

    # فعال یا غیرفعال بودن کانال‌ها
    is_telegram_enabled = models.BooleanField('فعال بودن تلگرام',default=True)
    is_email_enabled = models.BooleanField('فعال بودن ایمیل',default=False)
    is_sms_enabled = models.BooleanField('فعال بودن پیامک',default=False)

    # تعلیق ارسال هشدارها
    is_alerts_suspended = models.BooleanField('تعلیق بودن هشدار ها',default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"پروفایل  {self.user.username}"


# ساخت خودکار پروفایل هنگام ایجاد کاربر
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
